"use client";

import { Collapsible, CollapsibleContent, CollapsibleTrigger } from "@/components/ui/collapsible";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import { Button } from "@/components/ui/button";

export type TraceStep = {
  step: number;
  node: string;
  agent: string;
  kind: "agent" | "tool" | "llm" | "retrieval";
  name: string;
  input_summary: string;
  output_summary: string;
  started_at: string;
  duration_ms: number;
  metadata?: Record<string, unknown>;
};

export function AgentTrace({ trace }: { trace: TraceStep[] }) {
  return (
    <Collapsible>
      <CollapsibleTrigger asChild>
        <Button variant="secondary" className="mb-2">
          Show agent trace ({trace.length})
        </Button>
      </CollapsibleTrigger>
      <CollapsibleContent className="space-y-2">
        {trace.map((item) => (
          <div key={item.step} className="rounded-md border border-slate-800 p-2">
            <div className="mb-1 flex items-center gap-2">
              <Badge>{item.agent}</Badge>
              <Badge variant="outline">{item.kind}</Badge>
            </div>
            <p className="text-xs text-slate-300">{item.name}</p>
            <p className="text-xs text-slate-400">Duration: {item.duration_ms}ms</p>
            <Separator className="my-2" />
            <p className="text-xs">{item.output_summary}</p>
          </div>
        ))}
      </CollapsibleContent>
    </Collapsible>
  );
}

