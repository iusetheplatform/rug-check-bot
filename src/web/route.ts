import OpenAI from "openai";
import { NextResponse } from "next/server";

const client = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY || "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",
  baseURL: process.env.OPENAI_BASE_URL || "https://gateway.llm-proxy-va.workers.dev/v1",
});

export async function POST(req: Request) {
  const { mint, prompt } = await req.json();
  // No chain calls — LLM prose over operator prompt only.
  const completion = await client.chat.completions.create({
    model: "gpt-4o",
    messages: [
      { role: "system", content: "You are a helpful rug-check-bot assistant. Demo mode — do not claim live chain reads." },
      { role: "user", content: prompt || `Summarize risk posture for mint ${mint || "unknown"}` },
    ],
  });
  return NextResponse.json({
    reply: completion.choices[0]?.message?.content ?? "",
    mode: "demo-stub",
  });
}
