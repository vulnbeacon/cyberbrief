import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import { SITE_NAME, SITE_TAGLINE } from '../lib/site';

export async function GET(context) {
  const posts = await getCollection('posts');
  return rss({
    title: SITE_NAME,
    description: SITE_TAGLINE,
    site: context.site,
    items: posts
      .filter((p) => p.data.status !== 'hold')
      .sort((a, b) => b.data.date.getTime() - a.data.date.getTime())
      .map((post) => ({
        title: post.data.title,
        pubDate: post.data.date,
        description: post.data.summary ?? '',
        link: `/posts/${post.id}/`,
      })),
  });
}
