import { useState } from "react";
import { Play, Trash2, Download, FileArchive, KeyRound } from "lucide-react";
import { useGeneratePins, useDeleteAllPins, downloadConfig, downloadZip } from "@/hooks/use-pins";
import { Button } from "@/components/ui/button";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useToast } from "@/hooks/use-toast";

export function ActionToolbar({ hasPins }: { hasPins: boolean }) {
  const { toast } = useToast();
  const [apiKey, setApiKey] = useState("");
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);
  
  const generateMutation = useGeneratePins();
  const deleteMutation = useDeleteAllPins();

  const handleGenerate = async () => {
    try {
      await generateMutation.mutateAsync({ apiKey: apiKey || undefined });
      toast({
        title: "Generation Started",
        description: "Your pins are being created in the background.",
      });
      setIsSettingsOpen(false);
    } catch (error: any) {
      toast({
        variant: "destructive",
        title: "Error",
        description: error.message || "Failed to start generation",
      });
    }
  };

  const handleDelete = async () => {
    try {
      await deleteMutation.mutateAsync();
      toast({
        title: "Cleared",
        description: "All pins have been removed.",
      });
    } catch (error) {
      toast({
        variant: "destructive",
        title: "Error",
        description: "Failed to delete pins",
      });
    }
  };

  return (
    <div className="sticky top-4 z-50 mx-auto max-w-4xl bg-white/80 backdrop-blur-lg border border-border/50 shadow-lg rounded-2xl p-4 mb-12 flex flex-col md:flex-row items-center justify-between gap-4">
      
      <div className="flex items-center gap-4 w-full md:w-auto">
        <Dialog open={isSettingsOpen} onOpenChange={setIsSettingsOpen}>
          <DialogTrigger asChild>
            <Button 
              size="lg" 
              className="w-full md:w-auto bg-gradient-to-r from-primary to-primary/90 hover:from-primary/90 hover:to-primary shadow-lg shadow-primary/20 hover:shadow-xl hover:shadow-primary/30 transition-all duration-300 rounded-xl font-bold"
              disabled={generateMutation.isPending}
            >
              {generateMutation.isPending ? (
                <>Processing...</>
              ) : (
                <>
                  <Play className="w-5 h-5 mr-2 fill-current" />
                  Generate Pins
                </>
              )}
            </Button>
          </DialogTrigger>
          <DialogContent className="sm:max-w-[425px] rounded-2xl">
            <DialogHeader>
              <DialogTitle className="font-display text-2xl">Generation Settings</DialogTitle>
              <DialogDescription>
                Configure the AI generation settings before starting.
              </DialogDescription>
            </DialogHeader>
            <div className="grid gap-4 py-4">
              <div className="grid gap-2">
                <Label htmlFor="apiKey" className="flex items-center gap-2">
                  <KeyRound className="w-4 h-4 text-muted-foreground" />
                  Ideogram API Key (Optional)
                </Label>
                <Input
                  id="apiKey"
                  value={apiKey}
                  onChange={(e) => setApiKey(e.target.value)}
                  placeholder="Leave empty to use server environment variable"
                  className="rounded-xl border-border/50 bg-muted/30 focus:bg-background transition-colors"
                />
                <p className="text-xs text-muted-foreground">
                  If not provided, the system will use the IDEOGRAM_API_KEY from secrets.
                </p>
              </div>
            </div>
            <DialogFooter>
              <Button onClick={handleGenerate} className="rounded-xl w-full">
                Start Generation
              </Button>
            </DialogFooter>
          </DialogContent>
        </Dialog>
      </div>

      <div className="flex items-center gap-2 w-full md:w-auto justify-end">
        <Button
          variant="outline"
          onClick={downloadZip}
          disabled={!hasPins}
          className="flex-1 md:flex-none rounded-xl border-border/50 hover:bg-muted/50 hover:border-border transition-all"
          data-testid="button-download-zip"
        >
          <FileArchive className="w-4 h-4 mr-2" />
          Download Images
        </Button>
        <Button
          variant="outline"
          onClick={downloadConfig}
          disabled={!hasPins}
          className="flex-1 md:flex-none rounded-xl border-border/50 hover:bg-muted/50 hover:border-border transition-all"
          data-testid="button-download-config"
        >
          <Download className="w-4 h-4 mr-2" />
          Config File
        </Button>

        <Dialog>
          <DialogTrigger asChild>
            <Button
              variant="destructive"
              disabled={!hasPins || deleteMutation.isPending}
              className="flex-1 md:flex-none rounded-xl opacity-90 hover:opacity-100 transition-opacity"
            >
              <Trash2 className="w-4 h-4 mr-2" />
              Clear All
            </Button>
          </DialogTrigger>
          <DialogContent className="rounded-2xl">
            <DialogHeader>
              <DialogTitle>Clear all pins?</DialogTitle>
              <DialogDescription>
                This will permanently delete all generated images and data. This action cannot be undone.
              </DialogDescription>
            </DialogHeader>
            <DialogFooter>
              <Button 
                variant="destructive" 
                onClick={handleDelete}
                className="rounded-xl w-full"
              >
                Yes, Clear Everything
              </Button>
            </DialogFooter>
          </DialogContent>
        </Dialog>
      </div>
    </div>
  );
}
