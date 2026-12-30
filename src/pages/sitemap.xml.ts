import type { APIRoute } from 'astro';
import { getPublishedPosts } from '../lib/posts';
import { CATEGORIES, POSTS_PER_PAGE, absUrl } from '../lib/site';

function entry(loc: string, lastmod: string | undefined, changefreq: string, priority: string): string {
  const mod = lastmod ? `\n    <lastmod>${lastmod}</lastmod>` : '';
  return `  <url>\n    <loc>${loc}</loc>${mod}\n    <changefreq>${changefreq}</changefreq>\n    <priority>${priority}</priority>\n  </url>`;
}

export const GET: APIRoute = async () => {
  const posts = await getPublishedPosts();
  const newest = posts[0]?.data.date.toISOString();
  const urls: string[] = [
    entry(absUrl('/'), newest, 'daily', '1.0'),
    entry(absUrl('/about/'), undefined, 'monthly', '0.3'),
    entry(absUrl('/contact/'), undefined, 'monthly', '0.3'),
    entry(absUrl('/privacy/'), undefined, 'monthly', '0.2'),
  ];

  for (const cat of CATEGORIES) {
    const inCat = posts.filter((p) => p.data.category === cat.name);
    const totalPages = Math.max(1, Math.ceil(inCat.length / POSTS_PER_PAGE));
    for (let page = 1; page <= totalPages; page++) {
      const path = page === 1 ? `/category/${cat.slug}/` : `/category/${cat.slug}/${page}/`;
      urls.push(
        entry(absUrl(path), inCat[0]?.data.date.toISOString(), 'daily', page === 1 ? '0.6' : '0.4'),
      );
    }
  }

  for (const post of posts) {
    urls.push(
      entry(absUrl(`/posts/${post.id}/`), post.data.date.toISOString(), 'weekly', '0.8'),
    );
  }

  const xml =
    '<?xml version="1.0" encoding="UTF-8"?>\n' +
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    urls.join('\n') +
    '\n</urlset>\n';

  return new Response(xml, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
};
