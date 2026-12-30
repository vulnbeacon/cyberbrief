import { getCollection, type CollectionEntry } from 'astro:content';

export type Post = CollectionEntry<'posts'>;

export async function getPublishedPosts(): Promise<Post[]> {
  const posts = await getCollection('posts');
  return posts
    .filter((p) => p.data.status !== 'hold')
    .sort((a, b) => b.data.date.getTime() - a.data.date.getTime());
}

export async function getFeaturedPost(posts?: Post[]): Promise<Post | undefined> {
  const all = posts ?? (await getPublishedPosts());
  return all.find((p) => p.data.featured) ?? all[0];
}

export async function getRelatedPosts(post: Post, limit = 3): Promise<Post[]> {
  const all = await getPublishedPosts();
  const others = all.filter((p) => p.id !== post.id);
  const same = others.filter((p) => p.data.category === post.data.category);
  const rest = others.filter((p) => p.data.category !== post.data.category);
  return [...same, ...rest].slice(0, limit);
}
