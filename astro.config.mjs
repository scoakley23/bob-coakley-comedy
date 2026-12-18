import { defineConfig } from 'astro/config';

// SITE_URL and BASE_PATH are set by the GitHub Pages workflow.
// Before the custom domain is connected the site lives at
// https://<user>.github.io/<repo>/, so BASE_PATH is "/<repo>".
// Once bobcoakleycomedy.com points here, BASE_PATH becomes "/".
export default defineConfig({
  site: process.env.SITE_URL || 'https://bobcoakleycomedy.com',
  base: process.env.BASE_PATH || '/',
});
