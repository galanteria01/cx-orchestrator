"use client";

import { useState } from "react";
import type * as React from "react";

import { AgentTrace } from "@/components/AgentTrace";
import { Message } from "@/components/Message";
import { StatusChip } from "@/components/StatusChip";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { ScrollArea } from "@/components/ui/scroll-area";
import { useChatStream } from "@/lib/useChatStream";

export function Chat() {
  const [input, setInput] = useState("");
  const { messages, status, trace, loading, sendMessage } = useChatStream();

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!input.trim()) return;
    const message = input;
    setInput("");
    await sendMessage(message);
  }

  return (
    <Card className="mx-auto mt-4 w-full max-w-7xl">
      <CardHeader>
        <CardTitle>Customer Resolution Chat</CardTitle>
        <StatusChip label={status} loading={loading} />
      </CardHeader>
      <CardContent>
        <ScrollArea className="h-[68vh] min-h-[520px] rounded-md border border-slate-800 p-4">
          {messages.map((m, idx) => (
            <Message key={idx} role={m.role} content={m.content} />
          ))}
        </ScrollArea>
        <AgentTrace trace={trace} />
        <form onSubmit={onSubmit} className="mt-4 flex gap-2">
          <Input value={input} onChange={(e) => setInput(e.target.value)} placeholder="Type your issue..." />
          <Button type="submit" disabled={loading}>
            Send
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}

