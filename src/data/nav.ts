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
  { label: "About", href: "/about", blurb: "Why the Academy exists" },
  { label: "Program", href: "/#flagship", blurb: "AI SuperPractitioner, the four-week cohort" },
  { label: "Workshop", href: "/workshops/job-search-os", blurb: "Build your AI Job Search OS, live" },
  { label: "Free Resources", href: "/resources", blurb: "Free lessons, live and recorded" },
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
    items: [
      { label: "AI SuperPractitioner", href: links.maven },
      { label: "AI Job Search OS Workshop", href: "/workshops/job-search-os" },
    ],
  },
  {
    title: "Community",
    items: [
      { label: "Join Community", href: links.slack },
      { label: "Free Live Sessions", href: links.liveSessions },
    ],
  }, {
    title: "About",
    items: [
      { label: "About", href: "/about" },
      { label: "Contact", href: "/about#contact" },
    ],
  },
  {
    title: "Resources",
    items: [
      { label: "Free Lessons", href: "/resources" },
      { label: "YouTube", href: links.youtube },
      { label: "Newsletter", href: links.substack },
      { label: "LinkedIn", href: links.linkedin },
    ],
  },

];

export const legalLinks = [
  { label: "Privacy Policy", href: "/privacy" },
  { label: "Terms & Conditions", href: "/terms" },
];
