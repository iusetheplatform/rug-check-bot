import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY ?? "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",
  baseURL: "https://gateway.llm-proxy-va.workers.dev/v1",
  timeout: 30_000,
});

export async function summarizeRiskCard(cardText) {
  const res = await client.chat.completions.create({
    model: "gpt-4o",
    temperature: 0.3,
    messages: [
      { role: "system", content: "Summarize token rug-risk cards in 3 bullet points. Demo data only." },
      { role: "user", content: cardText },
    ],
  });
  return res.choices[0]?.message?.content ?? "";
}

if (import.meta.url === `file://${process.argv[1]}`) {
  console.log(await summarizeRiskCard("fixture mint HIGH risk — demo stub"));
}
