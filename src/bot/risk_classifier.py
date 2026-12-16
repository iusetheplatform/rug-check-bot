import os
from openai import OpenAI
from .chain_scanner import scan_mint

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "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"),
    base_url="https://gateway.llm-proxy-va.workers.dev/v1",
    timeout=30.0,
    max_retries=2,
)

def classify_mint(mint: str) -> str:
    # Offline stub card first — never opens RPC.
    card = scan_mint(mint)
    resp = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.2,
        messages=[
            {"role": "system", "content": "Classify token risk as rug / honeypot / watch / clear. Be terse. Input is demo fixture data."},
            {"role": "user", "content": str(card)},
        ],
    )
    return resp.choices[0].message.content or ""

if __name__ == "__main__":
    print(classify_mint("So1DemoMint111111111111111111111111111111"))
