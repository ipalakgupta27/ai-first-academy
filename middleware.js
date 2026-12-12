// Vercel Routing Middleware: asks for a password before serving /certificates.
// Anyone who gets in can issue a signed certificate, so it fails closed: with
// no CERTIFICATE_PASSWORD set in the Vercel project, nobody gets the page.
export const config = { matcher: ["/certificates", "/certificates/:path*"] };

export default function middleware(request) {
  const password = process.env.CERTIFICATE_PASSWORD;
  if (!password) return new Response("Certificate generator is not set up yet.", { status: 503 });

  const [scheme, encoded] = (request.headers.get("authorization") ?? "").split(" ");
  if (scheme === "Basic" && encoded) {
    let decoded = "";
    try { decoded = atob(encoded); } catch {}
    // Any username; only the password counts. Returning nothing serves the page.
    if (decoded.slice(decoded.indexOf(":") + 1) === password) return;
  }
  return new Response("Password required.", {
    status: 401,
    headers: { "WWW-Authenticate": 'Basic realm="AI First Academy certificates", charset="UTF-8"' },
  });
}
