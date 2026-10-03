import { links } from "./links";

/**
 * Single source of truth for the primary navigation. The desktop bar uses the
 * label only; the mobile sheet also shows the blurb.
 */
export interface NavItem {
  label: string;
  href: string;
  blurb: string;
}

export const navItems: NavItem[] = [
  // { label: "Learn", href: "#", blurb: "Find where you are, and what's next" },
  // { label: "Community", href: "/community", blurb: "Don't learn AI alone" },
  // { label: "Programs", href: "#", blurb: "Build your AI workforce" },
  // { label: "Resources", href: "#", blurb: "Guides, templates & videos" },
  // About now sits with the actions on the right of the bar, not in the nav.
];

/**
 * The footer sitemap. Trimmed to destinations that exist: the pages that ship,
 * the Maven cohort, and the channels in links.ts. Anything that was still a
 * "#" placeholder is gone rather than linking nowhere — add a row back here
 * when the page behind it is live.
 */
export const footerNav: { title: string; items: { label: string; href: string }[] }[] = [
  {
    title: "Program",
    items: [{ label: "AI SuperPractitioner", href: links.maven }],
  },
  {
    title: "Community",
    items: [
      { label: "Join Community", href: links.slack },
      { label: "Free Live Sessions", href: links.liveSessions },
    ],
  },
  {
    /* The channels live here now rather than in a separate social row along
       the bottom: one list of places to find the Academy, not two. */
    title: "Resources",
    items: [
      { label: "YouTube", href: links.youtube },
      { label: "Newsletter", href: links.substack },
      { label: "LinkedIn", href: links.linkedin },
      { label: "Slack", href: links.slack },
    ],
  },
  {
    title: "About",
    items: [
      { label: "About", href: "/about" },
      { label: "Contact", href: "/about#contact" },
    ],
  },
  {
    title: "Legal",
    items: [
      { label: "Privacy Policy", href: "/privacy" },
      { label: "Terms & Conditions", href: "/terms" },
    ],
  },
];

/* The social row that used to sit along the footer's bottom edge is gone —
   those channels are rows in the Resources column above. */
