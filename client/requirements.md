## Packages
framer-motion | For smooth animations and layout transitions
lucide-react | Icon set (already in base stack, just confirming usage)
clsx | Utility for conditional classes
tailwind-merge | Utility for merging tailwind classes

## Notes
Tailwind Config - extend fontFamily:
fontFamily: {
  display: ["var(--font-display)"],
  body: ["var(--font-body)"],
}
Polling mechanism required for `usePins` hook to check generation status.
Images served from `/api/uploads/:filename` (assumption based on prompt).
