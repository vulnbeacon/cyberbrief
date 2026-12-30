export const SITE_NAME = 'CyberBrief';
export const SITE_TAGLINE = 'Cybersecurity news and simple guides';

const rawBase = import.meta.env.BASE_URL || '/';
export const BASE = rawBase.endsWith('/') ? rawBase.slice(0, -1) : rawBase;

/** Prefix an absolute path with the site base (for GitHub Pages project sites). */
export function href(path: string): string {
  if (!path.startsWith('/')) path = '/' + path;
  return `${BASE}${path}`;
}

export function formatDate(d: Date): string {
  return d.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    timeZone: 'UTC',
  });
}
