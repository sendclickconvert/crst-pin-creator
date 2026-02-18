import { motion } from "framer-motion";
import { ExternalLink, Copy, AlertCircle, CheckCircle2, Loader2, Image as ImageIcon } from "lucide-react";
import type { Pin } from "@shared/schema";
import { useToast } from "@/hooks/use-toast";

interface PinCardProps {
  pin: Pin;
  index: number;
}

export function PinCard({ pin, index }: PinCardProps) {
  const { toast } = useToast();

  const handleCopy = (text: string, label: string) => {
    navigator.clipboard.writeText(text);
    toast({
      title: "Copied to clipboard",
      description: `${label} has been copied.`,
    });
  };

  const statusColor = {
    pending: "bg-yellow-500/10 text-yellow-600 border-yellow-200",
    processing: "bg-blue-500/10 text-blue-600 border-blue-200",
    completed: "bg-green-500/10 text-green-600 border-green-200",
    failed: "bg-red-500/10 text-red-600 border-red-200",
  }[pin.status] || "bg-gray-100 text-gray-600 border-gray-200";

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, delay: index * 0.05 }}
      className="group bg-card rounded-2xl overflow-hidden border border-border/50 shadow-sm hover:shadow-lg hover:border-primary/20 transition-all duration-300 flex flex-col h-full"
    >
      {/* Image Section */}
      <div className="relative aspect-[9/16] bg-muted/30 overflow-hidden border-b border-border/50">
        {pin.status === 'completed' && pin.imageUrl ? (
          <img
            src={pin.imageUrl}
            alt={pin.alt}
            className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
            loading="lazy"
          />
        ) : (
          <div className="absolute inset-0 flex flex-col items-center justify-center text-muted-foreground p-4 text-center">
            {pin.status === 'pending' && (
              <>
                <div className="w-12 h-12 rounded-full bg-yellow-100 flex items-center justify-center mb-3">
                  <Loader2 className="w-6 h-6 text-yellow-600 animate-spin" />
                </div>
                <p className="text-sm font-medium">Waiting in queue...</p>
              </>
            )}
            {pin.status === 'processing' && (
              <>
                <div className="w-12 h-12 rounded-full bg-blue-100 flex items-center justify-center mb-3">
                  <Loader2 className="w-6 h-6 text-blue-600 animate-spin" />
                </div>
                <p className="text-sm font-medium">Generating image...</p>
              </>
            )}
            {pin.status === 'failed' && (
              <>
                <div className="w-12 h-12 rounded-full bg-red-100 flex items-center justify-center mb-3">
                  <AlertCircle className="w-6 h-6 text-red-600" />
                </div>
                <p className="text-sm font-medium text-red-600">Generation Failed</p>
              </>
            )}
            {!['pending', 'processing', 'failed', 'completed'].includes(pin.status) && (
               <ImageIcon className="w-12 h-12 text-muted-foreground/30" />
            )}
          </div>
        )}

        {/* Status Badge */}
        <div className={`absolute top-3 right-3 px-3 py-1 rounded-full text-xs font-semibold border backdrop-blur-sm ${statusColor}`}>
          {pin.status.charAt(0).toUpperCase() + pin.status.slice(1)}
        </div>
      </div>

      {/* Content Section */}
      <div className="p-5 flex-1 flex flex-col space-y-4">
        <div>
          <h3 className="font-display font-bold text-lg leading-tight line-clamp-2 mb-1" title={pin.title}>
            {pin.title}
          </h3>
          <a
            href={pin.articleUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="text-xs text-muted-foreground hover:text-primary transition-colors flex items-center gap-1 w-fit"
          >
            <ExternalLink className="w-3 h-3" />
            {new URL(pin.articleUrl).hostname}
          </a>
        </div>

        <div className="space-y-3 pt-2 border-t border-border/50 mt-auto">
          <div>
            <div className="flex items-center justify-between text-xs font-medium text-muted-foreground mb-1">
              <span>Alt Text</span>
              <button
                onClick={() => handleCopy(pin.alt, "Alt text")}
                className="hover:text-primary transition-colors p-1"
                title="Copy alt text"
              >
                <Copy className="w-3 h-3" />
              </button>
            </div>
            <p className="text-xs text-foreground/80 line-clamp-2 bg-muted/50 p-2 rounded-md">
              {pin.alt}
            </p>
          </div>

          <div>
             <div className="flex items-center justify-between text-xs font-medium text-muted-foreground mb-1">
              <span>Image Prompt</span>
               <button
                onClick={() => handleCopy(pin.imagePrompt, "Prompt")}
                className="hover:text-primary transition-colors p-1"
                title="Copy prompt"
              >
                <Copy className="w-3 h-3" />
              </button>
            </div>
            <p className="text-xs text-foreground/80 line-clamp-1 bg-muted/50 p-2 rounded-md truncate">
              {pin.imagePrompt}
            </p>
          </div>
        </div>
      </div>
    </motion.div>
  );
}
