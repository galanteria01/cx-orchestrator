import { Avatar, AvatarFallback } from "@/components/ui/avatar";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";

export function Message({ role, content }: { role: "user" | "assistant"; content: string }) {
  const isUser = role === "user";
  const cleanedContent =
    role === "assistant" ? content.replace(/\s*\[[^\]]+\.(md|txt|pdf)\]/gi, "").trim() : content;
  return (
    <div className={`mb-3 flex w-full ${isUser ? "justify-end" : "justify-start"}`}>
      <Card className={`w-full max-w-[82%] ${isUser ? "border-slate-700 bg-slate-900/80" : "bg-slate-900"}`}>
        <CardContent
          className={`flex items-start gap-3 p-3 ${isUser ? "flex-row-reverse text-right" : "flex-row text-left"}`}
        >
          <Avatar>
            <AvatarFallback>{isUser ? "U" : "AI"}</AvatarFallback>
          </Avatar>
          <div className="space-y-1">
            <Badge variant="outline">{role}</Badge>
            <p className="text-sm whitespace-pre-wrap">{cleanedContent}</p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}

