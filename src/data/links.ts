/**
 * Every off-site destination the academy points at, in one place. Components
 * import from here rather than hard-coding a URL, so a moved channel is a
 * one-line change.
 */
export const links = {
  linkedin: "https://www.linkedin.com/in/keyurianand",
  youtube: "https://www.youtube.com/@AIFirstAcademy",
  /** The community itself — the Slack workspace, not a landing page. */
  slack: "https://aisuperpractitioner.slack.com/archives/C0BJKK6BTEY",
  /** Invite form for the free live sessions. */
  liveSessions:
    "https://docs.google.com/forms/d/e/1FAIpQLSfwfxKQgf4ZxogFJjfycos63YSqcObPNMfpp-O7rQTY4mPI1Q/viewform",
  substack: "https://keyurianand.substack.com",
  /** The flagship cohort, hosted on Maven: enrolment, schedule and payment. */
  maven: "https://maven.com/keyuri-anand/ai-powered-leaders",
} as const;

/** True for anything that leaves the site, so links can be opened in a new tab. */
export const isExternal = (href: string) => /^https?:\/\//.test(href);

/** Stripe Payment Link the workshop registration form redirects to. */
export const workshopPaymentLink = "https://buy.stripe.com/8x2cN5fvHaEved2ak4bAs03";
