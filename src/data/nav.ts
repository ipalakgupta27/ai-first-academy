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
