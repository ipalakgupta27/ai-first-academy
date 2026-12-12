/**
 * Everything a certificate says that isn't design.
 *
 * One template covers every credential the Academy issues; the kind chooses
 * the label in the corner and the line that introduces the title. Add a new
 * kind here rather than forking the component.
 */

export type CredentialKind = "completion" | "graduation" | "achievement";

interface Preset {
  /** Sits in the top-right corner of the certificate and on the share card. */
  label: string;
  /** Reads "<recipient> — <leadIn> — <title>". */
  leadIn: string;
}

export const presets: Record<CredentialKind, Preset> = {
  completion: {
    label: "Certificate of Completion",
    leadIn: "has successfully completed",
  },
  graduation: {
    label: "Certificate of Graduation",
    leadIn: "has graduated from",
  },
  achievement: {
    label: "Certificate of Achievement",
    leadIn: "earned the distinction of",
  },
};

export interface Credential {
  kind: CredentialKind;
  /** As the recipient writes it themselves. Long names still fit. */
  recipient: string;
  /** The programme, challenge or distinction being certified. */
  title: string;
  /** One line of scope under the title. Keep it to a sentence. */
  note?: string;
  /**
   * The strip above the signature. Exactly three reads best — the columns are
   * evenly divided and a fourth crowds them.
   */
  facts: { label: string; value: string }[];
  /** Appears under the QR code and resolves at `verifyUrl(id)`. */
  id: string;
}

/**
 * The issuing side of every certificate. Changing a name here changes it on
 * the certificate, the share card and the verification link at once.
 */
export const issuer = {
  name: "AI First Academy",
  signatory: "Keyuri Anand",
  signatoryRole: "Founder, AI First Academy",
  domain: "aifirstacademy.com",
  verifyBase: "https://aifirstacademy.com/verify",
};

export const verifyUrl = (id: string): string => `${issuer.verifyBase}/${id}`;

/** The same URL without its scheme — for printing next to the QR code. */
export const verifyLabel = (id: string): string =>
  verifyUrl(id).replace(/^https?:\/\//, "");

/**
 * Sample records. They drive the preview page and stand as the reference for
 * how much text each field comfortably holds.
 */
export const samples: Credential[] = [
  {
    kind: "completion",
    recipient: "Priya Raghunathan",
    title: "AI First Foundations",
    note: "Six weeks of guided practice in thinking, researching and creating with AI.",
    facts: [
      { label: "Issued", value: "14 September 2026" },
      { label: "Programme length", value: "6 weeks · 18 hours" },
      { label: "Cohort", value: "Autumn 2026" },
    ],
    id: "AFA-2026-0417",
  },
  {
    kind: "graduation",
    recipient: "Daniel Osei",
    title: "AI SuperPractitioner",
    note: "A full programme of applied work, reviewed and defended in front of peers.",
    facts: [
      { label: "Issued", value: "14 September 2026" },
      { label: "Programme length", value: "12 weeks · 60 hours" },
      { label: "Capstone", value: "Distinction" },
    ],
    id: "AFA-2026-0118",
  },
  {
    kind: "achievement",
    recipient: "Meera Krishnan",
    title: "30-Day Build Challenge",
    note: "Thirty consecutive days of shipping something built with AI.",
    facts: [
      { label: "Issued", value: "14 September 2026" },
      { label: "Streak", value: "30 of 30 days" },
      { label: "Community rank", value: "Top 5%" },
    ],
    id: "AFA-2026-C0092",
  },
];
