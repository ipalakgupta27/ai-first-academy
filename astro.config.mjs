// @ts-check
import { defineConfig } from 'astro/config';

import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
  site: 'https://aifirstacademy.ai',
  // The team-only certificate generator is not advertised.
  integrations: [sitemap({ filter: (page) => !page.includes('/certificates') })]
});