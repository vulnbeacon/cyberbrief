export const SITE_NAME = 'CyberBrief';
export const SITE_TAGLINE = 'Cybersecurity, made simple.';
export const SITE_DESC = 'Daily security news and plain-language guides. No jargon, no fear.';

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

export interface Category {
  slug: string;
  name: string;
  description: string;
}

export const CATEGORIES: Category[] = [
  {
    slug: 'vulnerabilities',
    name: 'Vulnerabilities',
    description: 'Software bugs and flaws that attackers can use, and how to patch them.',
  },
  {
    slug: 'malware',
    name: 'Malware',
    description: 'Ransomware, viruses, spyware and simple ways to stay clean.',
  },
  {
    slug: 'breaches',
    name: 'Breaches',
    description: 'Data leaks and what to do when your data is exposed.',
  },
  {
    slug: 'guides',
    name: 'Guides',
    description: 'Short, practical steps to stay safe online.',
  },
  {
    slug: 'news',
    name: 'News',
    description: 'Other cybersecurity news in plain language.',
  },
];

// Top menu shows these (News stays reachable from the sidebar and category pages).
export const MENU_SLUGS = ['vulnerabilities', 'malware', 'breaches', 'guides'];

export function getCategory(nameOrSlug: string): Category {
  const key = nameOrSlug.toLowerCase();
  return (
    CATEGORIES.find((c) => c.slug === key || c.name.toLowerCase() === key) ??
    CATEGORIES[CATEGORIES.length - 1]
  );
}

export function categoryPath(nameOrSlug: string): string {
  return href(`/category/${getCategory(nameOrSlug).slug}/`);
}

export const POSTS_PER_PAGE = 6;

export const SITE_URL = 'https://vulnbeacon.github.io';

/** Full public URL for a site path (handles the /cyberbrief base path). */
export function absUrl(path: string): string {
  if (/^https?:\/\//.test(path)) return path;
  return `${SITE_URL}${href(path)}`;
}
