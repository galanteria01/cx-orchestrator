import { NextRequest } from "next/server";

export const runtime = "nodejs";

export async function POST(req: NextRequest) {
  const body = await req.text();
  const backendUrl = process.env.BACKEND_CHAT_URL ?? "http://localhost:8000/chat";
  const upstream = await fetch(backendUrl, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body
  });
  return new Response(upstream.body, {
    headers: {
      "content-type": "text/event-stream",
      "cache-control": "no-cache",
      connection: "keep-alive"
    }
  });
}

