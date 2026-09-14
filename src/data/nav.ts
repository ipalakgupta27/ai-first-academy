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
  { label: "Learn", href: "#", blurb: "Find where you are, and what's next" },
  { label: "Community", href: "#", blurb: "Don't learn AI alone" },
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
      { label: "Join Community", href: "#" },
      { label: "Challenges", href: "#" },
      { label: "Events", href: "#" },
    ],
  },
  {
    title: "Resources",
    items: [
      { label: "YouTube", href: "#" },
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
  { label: "LinkedIn", href: "#" },
  { label: "YouTube", href: "#" },
  { label: "Instagram", href: "#" },
];
