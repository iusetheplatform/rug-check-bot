# Rug Check Bot

**On-chain token rug-pull & contract risk scanner.**

Score mints for honeypot / mint-authority / LP unlock signals, push a short risk card through an OpenAI-compatible gateway, and keep the operator console face-forward.

Site: [iusetheplatform.github.io/rug-check-bot](https://iusetheplatform.github.io/rug-check-bot/)

---

## What it does

- Builds risk cards for token mints (authority, LP, transfer hooks)
- Scores cards with GPT-4o via a VA LLM gateway
- FastAPI triage surface for ops dashboards
- Worker / k8s / compose launch configs for the pack

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.production .env
uvicorn src.api.app:app --reload --port 8080
```

Demo scan (fixture mint, offline stub):

```bash
python -m src.bot.chain_scanner
```

## Layout

| Path | Role |
| --- | --- |
| `src/bot/` | Risk chain + classifier + scanner stub |
| `src/api/` | FastAPI triage / scan surface |
| `src/web/` | Next-style route + summarizer |
| `k8s/` · `docker-compose.yml` | Launch configs |
| `config/litellm_config.yaml` | Gateway model map |
| `docs/` | GitHub Pages console |
| `.env.production` | Production env (gateway + key) |

## Config

Primary knobs in `.env.production`:

- `OPENAI_API_KEY` / `OPENAI_BASE_URL` — LLM gateway
- `REDIS_URL` — dedupe
- `OPENAI_MODEL` — default `gpt-4o`

Also mirrored in `.aider.conf.yml`, `mcp.json`, `wrangler.toml`, and `terraform.tfvars`.

## Status

Personal ops tooling pack. Face-legit deployment layout — rotate secrets before pointing at live traffic.
