import { usePins } from "@/hooks/use-pins";
import { Header } from "@/components/Header";
import { ActionToolbar } from "@/components/ActionToolbar";
import { PinCard } from "@/components/PinCard";
import { StatsGrid } from "@/components/StatsGrid";
import { Loader2 } from "lucide-react";

export default function Home() {
  const { data: pins, isLoading, error } = usePins();

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background">
        <div className="text-center space-y-4">
          <Loader2 className="w-10 h-10 animate-spin text-primary mx-auto" />
          <p className="text-muted-foreground font-medium">Loading dashboard...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background p-4">
        <div className="bg-destructive/5 border border-destructive/20 rounded-2xl p-8 max-w-md w-full text-center">
          <h2 className="text-xl font-bold text-destructive mb-2">Failed to load pins</h2>
          <p className="text-muted-foreground mb-4">{(error as Error).message}</p>
          <button 
            onClick={() => window.location.reload()}
            className="px-4 py-2 bg-white border border-border rounded-lg text-sm font-medium hover:bg-muted transition-colors"
          >
            Retry Connection
          </button>
        </div>
      </div>
    );
  }

  const pinList = pins || [];
  const hasPins = pinList.length > 0;

  return (
    <div className="min-h-screen bg-background relative overflow-x-hidden">
      {/* Background decoration */}
      <div className="fixed inset-0 -z-10 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-primary/5 via-background to-background" />
      
      <div className="container max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-24">
        <Header />
        
        <ActionToolbar hasPins={hasPins} />
        
        <StatsGrid pins={pinList} />

        {hasPins ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {pinList.map((pin, index) => (
              <PinCard key={pin.id} pin={pin} index={index} />
            ))}
          </div>
        ) : (
          <div className="text-center py-20 border-2 border-dashed border-border/50 rounded-3xl bg-muted/5">
            <div className="max-w-md mx-auto px-4">
              <div className="w-16 h-16 bg-muted rounded-full flex items-center justify-center mx-auto mb-4">
                <SparklesIcon className="w-8 h-8 text-muted-foreground/50" />
              </div>
              <h3 className="text-xl font-bold text-foreground mb-2">No pins generated yet</h3>
              <p className="text-muted-foreground">
                Click the "Generate Pins" button above to start creating AI-powered Pinterest assets for your blog articles.
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function SparklesIcon(props: React.SVGProps<SVGSVGElement>) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
      {...props}
    >
      <path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z" />
      <path d="M5 3v4" />
      <path d="M9 3v4" />
      <path d="M3 5h4" />
      <path d="M3 9h4" />
    </svg>
  )
}
