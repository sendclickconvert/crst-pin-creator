import { CheckCircle2, Clock, AlertCircle, Image as ImageIcon } from "lucide-react";
import type { Pin } from "@shared/schema";

interface StatsGridProps {
  pins: Pin[];
}

export function StatsGrid({ pins }: StatsGridProps) {
  const total = pins.length;
  const completed = pins.filter(p => p.status === 'completed').length;
  const pending = pins.filter(p => p.status === 'pending' || p.status === 'processing').length;
  const failed = pins.filter(p => p.status === 'failed').length;

  const stats = [
    {
      label: "Total Pins",
      value: total,
      icon: ImageIcon,
      color: "text-foreground",
      bg: "bg-muted"
    },
    {
      label: "Completed",
      value: completed,
      icon: CheckCircle2,
      color: "text-green-600",
      bg: "bg-green-100"
    },
    {
      label: "In Progress",
      value: pending,
      icon: Clock,
      color: "text-blue-600",
      bg: "bg-blue-100"
    },
    {
      label: "Failed",
      value: failed,
      icon: AlertCircle,
      color: "text-red-600",
      bg: "bg-red-100"
    }
  ];

  if (total === 0) return null;

  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
      {stats.map((stat, i) => (
        <div key={i} className="bg-card border border-border/50 rounded-xl p-4 flex items-center justify-between shadow-sm">
          <div>
            <p className="text-xs font-medium text-muted-foreground uppercase tracking-wider">{stat.label}</p>
            <p className="text-2xl font-bold font-display mt-1">{stat.value}</p>
          </div>
          <div className={`w-10 h-10 rounded-full ${stat.bg} flex items-center justify-center`}>
            <stat.icon className={`w-5 h-5 ${stat.color}`} />
          </div>
        </div>
      ))}
    </div>
  );
}
