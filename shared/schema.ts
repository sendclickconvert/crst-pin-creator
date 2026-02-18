import { pgTable, text, serial, timestamp, boolean } from "drizzle-orm/pg-core";
import { createInsertSchema } from "drizzle-zod";
import { z } from "zod";

export const pins = pgTable("pins", {
  id: serial("id").primaryKey(),
  filename: text("filename").notNull(),
  articleUrl: text("article_url").notNull(),
  title: text("title").notNull(),
  description: text("description").notNull(),
  alt: text("alt").notNull(),
  imagePrompt: text("image_prompt").notNull(),
  imageUrl: text("image_url"), // URL to the generated image (local or remote)
  status: text("status").notNull().default("pending"), // pending, processing, completed, failed
  createdAt: timestamp("created_at").defaultNow(),
});

export const insertPinSchema = createInsertSchema(pins).omit({ 
  id: true, 
  createdAt: true,
  status: true,
  imageUrl: true 
});

export type Pin = typeof pins.$inferSelect;
export type InsertPin = z.infer<typeof insertPinSchema>;

// Request types
export type GenerateRequest = {
  apiKey?: string; // Optional if env var is set
  boardName?: string;
  localPath?: string;
};

// Response types
export type PinResponse = Pin;
