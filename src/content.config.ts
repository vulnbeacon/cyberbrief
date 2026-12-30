import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const posts = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './content/posts' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    source: z.string().optional(),
    status: z.string().default('published'),
    summary: z.string().optional(),
    category: z.enum(['Vulnerabilities', 'Malware', 'Breaches', 'Guides', 'News']).default('News'),
    featured: z.boolean().default(false),
    image: z.string().optional(),
    tldr: z
      .array(z.object({ label: z.string(), text: z.string() }))
      .optional(),
  }),
});

export const collections = { posts };
