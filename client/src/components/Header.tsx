import { Sparkles } from "lucide-react";

export function Header() {
  return (
    <header className="py-8 md:py-12 text-center relative z-10">
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[300px] bg-primary/5 rounded-full blur-[100px] -z-10" />
      
      <div className="inline-flex items-center justify-center p-2 bg-white/50 backdrop-blur-md rounded-full border border-primary/10 shadow-sm mb-6">
        <span className="bg-primary/10 text-primary px-3 py-1 rounded-full text-xs font-bold mr-2">
          BETA
        </span>
        <span className="text-sm font-medium text-muted-foreground pr-2">
          Automated Pinterest Asset Generator
        </span>
      </div>

      <h1 className="text-4xl md:text-6xl font-display font-extrabold tracking-tight mb-4">
        CRST <span className="text-gradient">Pin Generator</span>
      </h1>
      
      <p className="text-lg text-muted-foreground max-w-2xl mx-auto leading-relaxed px-4">
        Generate high-converting Pinterest pins for your blog articles using AI.
        Optimized for 9:16 vertical format and ready for Ninja Pinner.
      </p>
    </header>
  );
}
