/**
 * A minimal QR encoder — byte mode, versions 1–10, all four error-correction
 * levels. Enough for a verification URL and nothing more.
 *
 * It lives here rather than coming from a package because the project carries
 * exactly one dependency on purpose. The certificate needs a real, scannable
 * code; this produces one at build time with no runtime and no install.
 *
 * Reference: ISO/IEC 18004. The tables below are the parts of that spec that
 * cannot be computed — block structure, alignment centres, version bits.
 */

export type Ecc = "L" | "M" | "Q" | "H";

/**
 * Per version and level: [ec codewords per block, group-1 blocks, group-1 data
 * codewords, group-2 blocks, group-2 data codewords]. Index 0 is unused so the
 * array index is the version number.
 */
const BLOCKS: Record<Ecc, number[][]> = {
  L: [
    [], [7, 1, 19, 0, 0], [10, 1, 34, 0, 0], [15, 1, 55, 0, 0], [20, 1, 80, 0, 0],
    [26, 1, 108, 0, 0], [18, 2, 68, 0, 0], [20, 2, 78, 0, 0], [24, 2, 97, 0, 0],
    [30, 2, 116, 0, 0], [18, 2, 68, 2, 69],
  ],
  M: [
    [], [10, 1, 16, 0, 0], [16, 1, 28, 0, 0], [26, 1, 44, 0, 0], [18, 2, 32, 0, 0],
    [24, 2, 43, 0, 0], [16, 4, 27, 0, 0], [18, 4, 31, 0, 0], [22, 2, 38, 2, 39],
    [22, 3, 36, 2, 37], [26, 4, 43, 1, 44],
  ],
  Q: [
    [], [13, 1, 13, 0, 0], [22, 1, 22, 0, 0], [18, 2, 17, 0, 0], [26, 2, 24, 0, 0],
    [18, 2, 15, 2, 16], [24, 4, 19, 0, 0], [18, 2, 14, 4, 15], [22, 4, 18, 2, 19],
    [20, 4, 16, 4, 17], [24, 6, 19, 2, 20],
  ],
  H: [
    [], [17, 1, 9, 0, 0], [28, 1, 16, 0, 0], [22, 2, 13, 0, 0], [16, 4, 9, 0, 0],
    [22, 2, 11, 2, 12], [28, 4, 15, 0, 0], [26, 4, 13, 1, 14], [26, 4, 14, 2, 15],
    [24, 4, 12, 4, 13], [28, 6, 15, 2, 16],
  ],
};

/** Alignment-pattern centre coordinates, by version. */
const ALIGN: number[][] = [
  [], [], [6, 18], [6, 22], [6, 26], [6, 30], [6, 34],
  [6, 22, 38], [6, 24, 42], [6, 26, 46], [6, 28, 50],
];

/** Pre-computed version information, versions 7–10. */
const VERSION_BITS: Record<number, number> = {
  7: 0x07c94, 8: 0x085bc, 9: 0x09a99, 10: 0x0a4d3,
};

const ECC_BITS: Record<Ecc, number> = { L: 1, M: 0, Q: 3, H: 2 };

/* -- GF(256) arithmetic, generator 0x11d ---------------------------------- */

const EXP = new Uint8Array(512);
const LOG = new Uint8Array(256);
{
  let x = 1;
  for (let i = 0; i < 255; i++) {
    EXP[i] = x;
    LOG[x] = i;
    x <<= 1;
    if (x & 0x100) x ^= 0x11d;
  }
  for (let i = 255; i < 512; i++) EXP[i] = EXP[i - 255];
}

const mul = (a: number, b: number): number =>
  a === 0 || b === 0 ? 0 : EXP[LOG[a] + LOG[b]];

/** The generator polynomial for `degree` error-correction codewords. */
function generator(degree: number): Uint8Array {
  let poly = new Uint8Array([1]);
  for (let i = 0; i < degree; i++) {
    const next = new Uint8Array(poly.length + 1);
    for (let j = 0; j < poly.length; j++) {
      next[j] ^= poly[j];
      next[j + 1] ^= mul(poly[j], EXP[i]);
    }
    poly = next;
  }
  return poly;
}

/** Polynomial division remainder — the error-correction codewords. */
function ecCodewords(data: Uint8Array, count: number): Uint8Array {
  const gen = generator(count);
  const rem = new Uint8Array(count);
  for (const byte of data) {
    const factor = byte ^ rem[0];
    rem.copyWithin(0, 1);
    rem[count - 1] = 0;
    for (let i = 0; i < count; i++) rem[i] ^= mul(gen[i + 1], factor);
  }
  return rem;
}

/* -- Encoding -------------------------------------------------------------- */

/** Total data codewords available at a version and level. */
function dataCapacity(version: number, ecc: Ecc): number {
  const [, g1, d1, g2, d2] = BLOCKS[ecc][version];
  return g1 * d1 + g2 * d2;
}

function chooseVersion(byteLength: number, ecc: Ecc): number {
  for (let v = 1; v <= 10; v++) {
    // 4 bits mode + 8 bits length (versions 1–9) or 16 (version 10+).
    const overhead = v < 10 ? 12 : 20;
    if (byteLength * 8 + overhead <= dataCapacity(v, ecc) * 8) return v;
  }
  throw new Error(
    `QR: ${byteLength} bytes does not fit in version 10 at level ${ecc}. ` +
      `Shorten the URL or lower the error-correction level.`,
  );
}

function bitStream(bytes: Uint8Array, version: number, ecc: Ecc): Uint8Array {
  const capacity = dataCapacity(version, ecc);
  const bits: number[] = [];
  const push = (value: number, width: number) => {
    for (let i = width - 1; i >= 0; i--) bits.push((value >> i) & 1);
  };

  push(0b0100, 4); // byte mode
  push(bytes.length, version < 10 ? 8 : 16);
  for (const byte of bytes) push(byte, 8);

  // Terminator, then pad to a whole byte, then alternating pad codewords.
  push(0, Math.min(4, capacity * 8 - bits.length));
  while (bits.length % 8) bits.push(0);

  const out = new Uint8Array(capacity);
  for (let i = 0; i < bits.length; i += 8) {
    let byte = 0;
    for (let j = 0; j < 8; j++) byte = (byte << 1) | bits[i + j];
    out[i / 8] = byte;
  }
  for (let i = bits.length / 8; i < capacity; i++) {
    out[i] = i % 2 === bits.length / 8 % 2 ? 0xec : 0x11;
  }
  return out;
}

/** Split into blocks, add error correction, interleave. */
function finalCodewords(data: Uint8Array, version: number, ecc: Ecc): Uint8Array {
  const [ecPerBlock, g1, d1, g2, d2] = BLOCKS[ecc][version];
  const dataBlocks: Uint8Array[] = [];
  const ecBlocks: Uint8Array[] = [];

  let offset = 0;
  for (let i = 0; i < g1 + g2; i++) {
    const size = i < g1 ? d1 : d2;
    const block = data.subarray(offset, offset + size);
    offset += size;
    dataBlocks.push(block);
    ecBlocks.push(ecCodewords(block, ecPerBlock));
  }

  const out: number[] = [];
  const maxData = Math.max(d1, d2);
  for (let i = 0; i < maxData; i++) {
    for (const block of dataBlocks) if (i < block.length) out.push(block[i]);
  }
  for (let i = 0; i < ecPerBlock; i++) {
    for (const block of ecBlocks) out.push(block[i]);
  }
  return new Uint8Array(out);
}

/* -- Matrix ---------------------------------------------------------------- */

type Grid = { modules: boolean[][]; reserved: boolean[][]; size: number };

function blankGrid(version: number): Grid {
  const size = version * 4 + 17;
  const make = () =>
    Array.from({ length: size }, () => new Array<boolean>(size).fill(false));
  return { modules: make(), reserved: make(), size };
}

function placeFunctionPatterns(grid: Grid, version: number): void {
  const { modules, reserved, size } = grid;

  const set = (r: number, c: number, on: boolean) => {
    modules[r][c] = on;
    reserved[r][c] = true;
  };

  // Finder patterns and their separators.
  for (const [row, col] of [[0, 0], [0, size - 7], [size - 7, 0]]) {
    for (let r = -1; r <= 7; r++) {
      for (let c = -1; c <= 7; c++) {
        const rr = row + r;
        const cc = col + c;
        if (rr < 0 || rr >= size || cc < 0 || cc >= size) continue;
        const ring = Math.max(Math.abs(r - 3), Math.abs(c - 3));
        set(rr, cc, r >= 0 && r <= 6 && c >= 0 && c <= 6 && ring !== 2);
      }
    }
  }

  // Timing patterns.
  for (let i = 8; i < size - 8; i++) {
    set(6, i, i % 2 === 0);
    set(i, 6, i % 2 === 0);
  }

  // Alignment patterns — skipped where they would collide with a finder.
  const centres = ALIGN[version];
  for (const row of centres) {
    for (const col of centres) {
      const nearFinder =
        (row <= 8 && col <= 8) ||
        (row <= 8 && col >= size - 9) ||
        (row >= size - 9 && col <= 8);
      if (nearFinder) continue;
      for (let r = -2; r <= 2; r++) {
        for (let c = -2; c <= 2; c++) {
          set(row + r, col + c, Math.max(Math.abs(r), Math.abs(c)) !== 1);
        }
      }
    }
  }

  // Dark module.
  set(size - 8, 8, true);

  // Reserve the format-information strips.
  for (let i = 0; i < 9; i++) {
    if (!reserved[8][i]) reserved[8][i] = true;
    if (!reserved[i][8]) reserved[i][8] = true;
  }
  for (let i = 0; i < 8; i++) {
    reserved[8][size - 1 - i] = true;
    reserved[size - 1 - i][8] = true;
  }

  // Version information, versions 7 and up.
  if (version >= 7) {
    const bits = VERSION_BITS[version];
    for (let i = 0; i < 18; i++) {
      const on = ((bits >> i) & 1) === 1;
      const a = Math.floor(i / 3);
      const b = (i % 3) + size - 11;
      set(b, a, on);
      set(a, b, on);
    }
  }
}

/** Walk the zig-zag data path, skipping the vertical timing column. */
function placeData(grid: Grid, codewords: Uint8Array): void {
  const { modules, reserved, size } = grid;
  let bit = 0;
  let upward = true;

  for (let right = size - 1; right >= 1; right -= 2) {
    if (right === 6) right = 5; // the timing column is not part of the path
    for (let step = 0; step < size; step++) {
      const row = upward ? size - 1 - step : step;
      for (const col of [right, right - 1]) {
        if (reserved[row][col]) continue;
        const byte = codewords[bit >> 3];
        modules[row][col] = byte !== undefined && ((byte >> (7 - (bit & 7))) & 1) === 1;
        bit++;
      }
    }
    upward = !upward;
  }
}

const MASKS: ((r: number, c: number) => boolean)[] = [
  (r, c) => (r + c) % 2 === 0,
  (r) => r % 2 === 0,
  (_r, c) => c % 3 === 0,
  (r, c) => (r + c) % 3 === 0,
  (r, c) => (Math.floor(r / 2) + Math.floor(c / 3)) % 2 === 0,
  (r, c) => ((r * c) % 2) + ((r * c) % 3) === 0,
  (r, c) => (((r * c) % 2) + ((r * c) % 3)) % 2 === 0,
  (r, c) => (((r + c) % 2) + ((r * c) % 3)) % 2 === 0,
];

function applyMask(grid: Grid, mask: number): boolean[][] {
  const out = grid.modules.map((row) => row.slice());
  for (let r = 0; r < grid.size; r++) {
    for (let c = 0; c < grid.size; c++) {
      if (!grid.reserved[r][c] && MASKS[mask](r, c)) out[r][c] = !out[r][c];
    }
  }
  return out;
}

function placeFormat(modules: boolean[][], size: number, ecc: Ecc, mask: number): void {
  const data = (ECC_BITS[ecc] << 3) | mask;
  let rem = data;
  for (let i = 0; i < 10; i++) rem = (rem << 1) ^ ((rem >> 9) * 0x537);
  const bits = ((data << 10) | rem) ^ 0x5412;

  // Both copies are written most-significant bit first along these paths.
  const copy1: [number, number][] = [
    [8, 0], [8, 1], [8, 2], [8, 3], [8, 4], [8, 5], [8, 7], [8, 8],
    [7, 8], [5, 8], [4, 8], [3, 8], [2, 8], [1, 8], [0, 8],
  ];
  const copy2: [number, number][] = [];
  for (let i = 0; i < 7; i++) copy2.push([size - 1 - i, 8]);
  for (let i = 7; i < 15; i++) copy2.push([8, size - 15 + i]);

  for (let i = 0; i < 15; i++) {
    const on = ((bits >> (14 - i)) & 1) === 1;
    modules[copy1[i][0]][copy1[i][1]] = on;
    modules[copy2[i][0]][copy2[i][1]] = on;
  }
  modules[size - 8][8] = true; // dark module, restated
}

/** The four penalty rules from the spec; lower is better. */
function penalty(modules: boolean[][], size: number): number {
  let score = 0;

  // Rule 1 — runs of five or more same-coloured modules in a line.
  for (let i = 0; i < size; i++) {
    for (const horizontal of [true, false]) {
      let run = 1;
      for (let j = 1; j < size; j++) {
        const a = horizontal ? modules[i][j] : modules[j][i];
        const b = horizontal ? modules[i][j - 1] : modules[j - 1][i];
        if (a === b) {
          run++;
          if (run === 5) score += 3;
          else if (run > 5) score += 1;
        } else run = 1;
      }
    }
  }

  // Rule 2 — 2x2 blocks of one colour.
  for (let r = 0; r < size - 1; r++) {
    for (let c = 0; c < size - 1; c++) {
      const v = modules[r][c];
      if (v === modules[r][c + 1] && v === modules[r + 1][c] && v === modules[r + 1][c + 1]) {
        score += 3;
      }
    }
  }

  // Rule 3 — the 1:1:3:1:1 finder ratio with a four-module light area on
  // either side. The symbol edge counts as light: the quiet zone supplies it.
  const CORE = [true, false, true, true, true, false, true];
  const ratioHits = (get: (i: number) => boolean): number => {
    let hits = 0;
    let i = 0;
    while (i <= size - 7) {
      let found = true;
      for (let k = 0; k < 7; k++) {
        if (get(i + k) !== CORE[k]) {
          found = false;
          break;
        }
      }
      if (!found) {
        i++;
        continue;
      }
      const clear = (from: number, to: number) => {
        for (let k = Math.max(0, from); k < Math.min(size, to); k++) if (get(k)) return false;
        return true;
      };
      if (clear(i - 4, i) || clear(i + 7, i + 11)) {
        hits += 40;
        i += 7;
      } else {
        // Not enough light either side — the next possible match starts at the
        // third dark module of this one.
        i += 4;
      }
    }
    return hits;
  };
  for (let i = 0; i < size; i++) {
    score += ratioHits((k) => modules[i][k]);
    score += ratioHits((k) => modules[k][i]);
  }

  // Rule 4 — deviation from an even split of dark and light.
  let dark = 0;
  for (const row of modules) for (const v of row) if (v) dark++;
  const percent = (dark * 100) / (size * size);
  score += Math.floor(Math.abs(percent - 50) / 5) * 10;

  return score;
}

/**
 * Encode `text` and return the module grid — `true` is a dark module.
 * The quiet zone is not included; add it when rendering.
 */
export function qrMatrix(text: string, ecc: Ecc = "M"): boolean[][] {
  const bytes = new TextEncoder().encode(text);
  const version = chooseVersion(bytes.length, ecc);

  const grid = blankGrid(version);
  placeFunctionPatterns(grid, version);
  placeData(grid, finalCodewords(bitStream(bytes, version, ecc), version, ecc));

  let best: boolean[][] | null = null;
  let bestScore = Infinity;
  for (let mask = 0; mask < 8; mask++) {
    const candidate = applyMask(grid, mask);
    placeFormat(candidate, grid.size, ecc, mask);
    const score = penalty(candidate, grid.size);
    if (score < bestScore) {
      bestScore = score;
      best = candidate;
    }
  }
  return best!;
}

/**
 * The dark modules as a single SVG path, one module per unit. Draw it inside a
 * viewBox of `size + 2 * quietZone`, offset by the quiet zone.
 */
export function qrPath(modules: boolean[][], quietZone = 2): string {
  const parts: string[] = [];
  modules.forEach((row, r) => {
    let c = 0;
    while (c < row.length) {
      if (!row[c]) {
        c++;
        continue;
      }
      // Merge horizontal runs into one rect — far fewer path commands.
      let run = 1;
      while (c + run < row.length && row[c + run]) run++;
      parts.push(`M${c + quietZone} ${r + quietZone}h${run}v1h-${run}z`);
      c += run;
    }
  });
  return parts.join("");
}

/** Convenience: the full `<svg>` markup for `text`. */
export function qrSvg(text: string, ecc: Ecc = "M", quietZone = 2): string {
  const modules = qrMatrix(text, ecc);
  const extent = modules.length + quietZone * 2;
  return (
    `<svg viewBox="0 0 ${extent} ${extent}" xmlns="http://www.w3.org/2000/svg" ` +
    `shape-rendering="crispEdges" role="img">` +
    `<path d="${qrPath(modules, quietZone)}" fill="currentColor"/></svg>`
  );
}
