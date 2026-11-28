import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const blog = defineCollection({
    loader: glob({
        pattern: "**/*.md",
        base: "./src/content/blog"
    }),

    schema: z.object({
        title: z.string(),
        description: z.string(),
        category: z.string(),
        image: z.string(),
        date: z.coerce.date(),
        readTime: z.string(),
        featured: z.boolean().default(false),
        draft: z.boolean().default(false),
        tags: z.array(z.string()).default([])
    })
});

export const collections = { blog };