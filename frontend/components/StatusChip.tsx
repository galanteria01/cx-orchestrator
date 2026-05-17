import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";

export function StatusChip({ label, loading }: { label: string; loading: boolean }) {
  if (loading) {
    return <Skeleton className="h-6 w-40" />;
  }
  return <Badge variant="secondary">{label}</Badge>;
}

