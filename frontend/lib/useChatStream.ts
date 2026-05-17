"use client";

import { useMemo, useState } from "react";

import { TraceStep } from "@/components/AgentTrace";

type Message = { role: "user" | "assistant"; content: string };

export function useChatStream() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [status, setStatus] = useState("Idle");
  const [trace, setTrace] = useState<TraceStep[]>([]);
  const [loading, setLoading] = useState(false);
  const [threadId, setThreadId] = useState<string>(() => globalThis?.localStorage?.getItem("thread_id") ?? "");

  const assistantText = useMemo(
    () => messages.filter((m) => m.role === "assistant").at(-1)?.content ?? "",
    [messages]
  );

  async function sendMessage(message: string) {
    setLoading(true);
    setStatus("Routing...");
    setMessages((prev) => [...prev, { role: "user", content: message }, { role: "assistant", content: "" }]);

    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ message, thread_id: threadId || undefined, user_id: "guest" })
    });

    if (!res.body) {
      setLoading(false);
      return;
    }

    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const events = buffer.split("\n\n");
      buffer = events.pop() ?? "";
      for (const event of events) {
        if (!event.startsWith("data: ")) continue;
        const payload = JSON.parse(event.slice(6));
        if (payload.type === "status") {
          setStatus(payload.label);
        } else if (payload.type === "token") {
          const tokenText =
            typeof payload.text === "string"
              ? payload.text
              : Array.isArray(payload.text)
                ? payload.text.join("")
                : "";
          if (!tokenText) continue;
          setMessages((prev) => {
            const copy = [...prev];
            copy[copy.length - 1] = {
              role: "assistant",
              content: (copy[copy.length - 1]?.content ?? "") + tokenText
            };
            return copy;
          });
        } else if (payload.type === "trace") {
          setTrace((prev) => [...prev, payload.step]);
        } else if (payload.type === "done") {
          setTrace(payload.trace ?? []);
          if (payload.final_text) {
            setMessages((prev) => {
              const copy = [...prev];
              const last = copy[copy.length - 1];
              if (last?.role === "assistant" && !last.content.trim()) {
                copy[copy.length - 1] = { role: "assistant", content: payload.final_text };
              }
              return copy;
            });
          }
          if (payload.thread_id) {
            setThreadId(payload.thread_id);
            localStorage.setItem("thread_id", payload.thread_id);
          }
          setStatus("Completed");
        } else if (payload.type === "error") {
          setStatus(`Error: ${payload.message}`);
        }
      }
    }
    setLoading(false);
  }

  return { messages, status, trace, loading, sendMessage, assistantText };
}

