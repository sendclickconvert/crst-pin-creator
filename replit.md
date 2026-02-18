# CRST Pin Generator

## Overview

This is an AI-powered Pinterest pin generator designed to create high-converting vertical pins (9:16 format) for blog articles. The application generates pin images, metadata, and exports them in a format compatible with Ninja Pinner automation tool. Users can trigger batch generation, monitor progress through a dashboard, and download completed assets as a zip archive or configuration file.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript
- **Routing**: Wouter (lightweight router)
- **State Management**: TanStack React Query for server state with 3-second polling for real-time generation progress
- **Styling**: Tailwind CSS with custom design tokens (CSS variables for theming)
- **UI Components**: shadcn/ui component library (Radix UI primitives with custom styling)
- **Animations**: Framer Motion for smooth transitions
- **Build Tool**: Vite with React plugin

The frontend is a single-page application with a dashboard showing pin cards in a grid layout. Each card displays generation status (pending/processing/completed/failed), the generated image when ready, and metadata fields.

### Backend Architecture
- **Framework**: Express.js with TypeScript
- **API Pattern**: REST endpoints defined in `shared/routes.ts` with Zod schemas for validation
- **File Storage**: Local filesystem (`public/pins/` directory) for generated images
- **Build**: esbuild for production bundling with selective dependency bundling for cold start optimization

Key API endpoints:
- `GET /api/pins` - List all pins with their status
- `POST /api/generate` - Trigger batch generation (accepts optional API key)
- `GET /api/download/config` - Download Ninja Pinner configuration
- `GET /api/download/zip` - Download all assets as zip archive

### Data Storage
- **Database**: PostgreSQL via Drizzle ORM
- **Schema**: Single `pins` table storing filename, article URL, title, description, alt text, image prompt, image URL, status, and timestamps
- **Migrations**: Drizzle Kit for schema management (`db:push` command)

### Code Organization
```
client/           # React frontend
  src/
    components/   # UI components (Header, PinCard, ActionToolbar, etc.)
    components/ui/# shadcn/ui component library
    hooks/        # Custom hooks (use-pins, use-toast)
    pages/        # Page components (Home, not-found)
    lib/          # Utilities (queryClient, utils)
server/           # Express backend
  index.ts        # Server entry point
  routes.ts       # API route handlers
  storage.ts      # Database access layer
  db.ts           # Drizzle database connection
shared/           # Shared between client/server
  schema.ts       # Drizzle schema + Zod types
  routes.ts       # API contract definitions
```

### Key Design Decisions

1. **Shared Type System**: The `shared/` directory contains schema definitions used by both frontend and backend, ensuring type safety across the stack.

2. **Polling-Based Progress**: Rather than WebSockets, the frontend polls every 3 seconds to check generation status. This simplifies the architecture while providing near-real-time updates.

3. **Hardcoded Pin Data**: Pin metadata (titles, descriptions, prompts) is currently defined as a static array in `server/routes.ts`. This allows for predetermined content while the image generation is dynamic.

4. **Status State Machine**: Pins progress through states: pending → processing → completed/failed. This allows the UI to show appropriate feedback at each stage.

## External Dependencies

### Database
- **PostgreSQL**: Primary data store, connection via `DATABASE_URL` environment variable
- **Drizzle ORM**: Type-safe database queries and schema management

### AI/Image Generation
- The system is designed to integrate with an image generation API (prompts are prepared in PIN_DATA)
- API key can be provided per-request or via environment variable

### Third-Party Services
- **Google Fonts**: Outfit and Plus Jakarta Sans font families loaded via CDN

### Key NPM Packages
- `archiver`: Creating zip archives for bulk downloads
- `@tanstack/react-query`: Server state management with caching
- `drizzle-orm` / `drizzle-zod`: Database ORM with Zod schema generation
- `framer-motion`: Animation library
- `wouter`: Client-side routing
- `zod`: Runtime type validation

### Environment Variables Required
- `DATABASE_URL`: PostgreSQL connection string (required)
- API key for image generation service (optional, can be provided per-request)