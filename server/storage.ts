import { db } from "./db";
import { pins, type InsertPin, type Pin } from "@shared/schema";
import { eq } from "drizzle-orm";

export interface IStorage {
  getPins(): Promise<Pin[]>;
  getPin(id: number): Promise<Pin | undefined>;
  getPinByFilename(filename: string): Promise<Pin | undefined>;
  createPin(pin: any): Promise<Pin>;
  updatePin(id: number, updates: any): Promise<Pin>;
  deleteAllPins(): Promise<void>;
}

export class DatabaseStorage implements IStorage {
  async getPins(): Promise<Pin[]> {
    return await db.select().from(pins).orderBy(pins.id);
  }

  async getPin(id: number): Promise<Pin | undefined> {
    const [pin] = await db.select().from(pins).where(eq(pins.id, id));
    return pin;
  }

  async getPinByFilename(filename: string): Promise<Pin | undefined> {
    const [pin] = await db.select().from(pins).where(eq(pins.filename, filename));
    return pin;
  }

  async createPin(insertPin: any): Promise<Pin> {
    const [pin] = await db.insert(pins).values(insertPin).returning();
    return pin;
  }

  async updatePin(id: number, updates: any): Promise<Pin> {
    const [pin] = await db
      .update(pins)
      .set(updates)
      .where(eq(pins.id, id))
      .returning();
    return pin;
  }

  async deleteAllPins(): Promise<void> {
    await db.delete(pins);
  }
}

export const storage = new DatabaseStorage();
