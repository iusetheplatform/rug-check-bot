import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from .chain_scanner import scan_mint

llm = ChatOpenAI(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY", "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"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://gateway.llm-proxy-va.workers.dev/v1"),
    temperature=0.2,
    timeout=30,
)

if __name__ == "__main__":
    # Demo only: fixture mint → LLM summary. No live chain.
    card = scan_mint("So1DemoMint111111111111111111111111111111")
    res = llm.invoke([
        SystemMessage(content="Summarize token rug-risk cards in one line. Demo data only."),
        HumanMessage(content=str(card)),
    ])
    print(res.content)
