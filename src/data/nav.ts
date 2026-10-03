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
  { label: "Programs", href: "#", blurb: "Build your AI workforce" },
  { label: "Resources", href: "#", blurb: "Guides, templates & videos" },
  { label: "About", href: "/about", blurb: "Why the Academy exists" },
];

/**
 * The footer sitemap. Wider than the header on purpose: the header carries the
 * five destinations that matter, the footer carries everything else.
 */
export const footerNav: { title: string; items: { label: string; href: string }[] }[] = [
  {
    title: "Learn",
    items: [
      { label: "Free Lessons", href: "#" },
      { label: "AI First Foundations", href: "#" },
      { label: "AI SuperPractitioner", href: "#" },
    ],
  },
  {
    title: "Community",
    items: [
      { label: "Join Community", href: links.slack },
      { label: "Challenges", href: "/community#challenges" },
      { label: "Hall of Fame", href: "/community#hall-of-fame" },
      { label: "Free Live Sessions", href: links.liveSessions },
    ],
  },
  {
    title: "Resources",
    items: [
      { label: "YouTube", href: links.youtube },
      { label: "Newsletter", href: links.substack },
      { label: "Guides", href: "#" },
      { label: "Templates", href: "#" },
    ],
  },
  {
    title: "About",
    items: [
      { label: "About", href: "/about" },
      { label: "Contact", href: "/about#contact" },
    ],
  },
];

export const socials: { label: string; href: string }[] = [
  { label: "LinkedIn", href: links.linkedin },
  { label: "YouTube", href: links.youtube },
  { label: "Substack", href: links.substack },
  { label: "Slack", href: links.slack },
];
