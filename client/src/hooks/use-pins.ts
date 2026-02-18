import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { api, buildUrl } from "@shared/routes";
import { z } from "zod";

// ============================================
// HOOKS for Pin Operations
// ============================================

// GET /api/pins
export function usePins() {
  return useQuery({
    queryKey: [api.pins.list.path],
    queryFn: async () => {
      const res = await fetch(api.pins.list.path, { credentials: "include" });
      if (!res.ok) throw new Error('Failed to fetch pins');
      return api.pins.list.responses[200].parse(await res.json());
    },
    // Poll every 3 seconds to check for generation progress
    refetchInterval: 3000,
  });
}

// POST /api/generate
export function useGeneratePins() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (params?: { apiKey?: string }) => {
      const res = await fetch(api.pins.generate.path, {
        method: api.pins.generate.method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(params || {}),
        credentials: "include",
      });

      if (!res.ok) {
        if (res.status === 400) {
          const error = api.pins.generate.responses[400].parse(await res.json());
          throw new Error(error.message);
        }
        if (res.status === 500) {
          const error = api.pins.generate.responses[500].parse(await res.json());
          throw new Error(error.message);
        }
        throw new Error('Failed to start generation');
      }
      return api.pins.generate.responses[202].parse(await res.json());
    },
    // Invalidate immediately to show "pending" state
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [api.pins.list.path] }),
  });
}

// DELETE /api/pins (Clear all)
export function useDeleteAllPins() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async () => {
      const res = await fetch(api.pins.deleteAll.path, {
        method: api.pins.deleteAll.method,
        credentials: "include",
      });
      if (!res.ok) throw new Error('Failed to delete pins');
    },
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [api.pins.list.path] }),
  });
}

// Helper to trigger configuration download
export function downloadConfig() {
  window.open(api.pins.downloadConfig.path, '_blank');
}

// Helper to trigger zip download of all images
export function downloadZip() {
  window.open(api.pins.downloadZip.path, '_blank');
}
