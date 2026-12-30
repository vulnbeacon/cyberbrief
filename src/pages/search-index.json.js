import { getPublishedPosts } from '../lib/posts';
import { href, getCategory, formatDate } from '../lib/site';

export async function GET() {
  const posts = await getPublishedPosts();
  const items = posts.map((post) => {
    const cat = getCategory(post.data.category);
    return {
      title: post.data.title,
      summary: post.data.summary ?? '',
      category: cat.name,
      categorySlug: cat.slug,
      date: formatDate(post.data.date),
      url: href(`/posts/${post.id}/`),
    };
  });
  return new Response(JSON.stringify(items), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
}
