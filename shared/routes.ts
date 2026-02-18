import { z } from 'zod';
import { insertPinSchema, pins } from './schema';

export const errorSchemas = {
  validation: z.object({
    message: z.string(),
    field: z.string().optional(),
  }),
  notFound: z.object({
    message: z.string(),
  }),
  internal: z.object({
    message: z.string(),
  }),
};

export const api = {
  pins: {
    list: {
      method: 'GET' as const,
      path: '/api/pins',
      responses: {
        200: z.array(z.custom<typeof pins.$inferSelect>()),
      },
    },
    generate: {
      method: 'POST' as const,
      path: '/api/generate',
      input: z.object({
        apiKey: z.string().optional(),
      }).optional(),
      responses: {
        202: z.object({ message: z.string() }), // Accepted/Started
        400: errorSchemas.validation,
        500: errorSchemas.internal,
      },
    },
    downloadConfig: {
      method: 'GET' as const,
      path: '/api/download/config',
      responses: {
        200: z.any(), // File download
      },
    },
    downloadZip: {
      method: 'GET' as const,
      path: '/api/download/zip',
      responses: {
        200: z.any(), // Zip file download
      },
    },
    deleteAll: {
      method: 'DELETE' as const,
      path: '/api/pins',
      responses: {
        204: z.void(),
      },
    }
  },
};

export function buildUrl(path: string, params?: Record<string, string | number>): string {
  let url = path;
  if (params) {
    Object.entries(params).forEach(([key, value]) => {
      if (url.includes(`:${key}`)) {
        url = url.replace(`:${key}`, String(value));
      }
    });
  }
  return url;
}
