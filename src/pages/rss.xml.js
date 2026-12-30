import rss from '@astrojs/rss';
import { getPublishedPosts } from '../lib/posts';
import { SITE_NAME, SITE_DESC, getCategory } from '../lib/site';

export async function GET(context) {
  const posts = await getPublishedPosts();
  return rss({
    title: SITE_NAME,
    description: SITE_DESC,
    site: context.site,
    items: posts.map((post) => ({
      title: post.data.title,
      pubDate: post.data.date,
      description: post.data.summary ?? '',
      categories: [getCategory(post.data.category).name],
      link: `/posts/${post.id}/`,
    })),
  });
}
