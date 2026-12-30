import { defineConfig } from 'astro/config';

// GitHub Pages project site: https://vulnbeacon.github.io/cyberbrief/
export default defineConfig({
  site: 'https://vulnbeacon.github.io',
  base: '/cyberbrief',
  output: 'static',
});
