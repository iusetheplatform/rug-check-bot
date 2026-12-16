#!/usr/bin/env bash
set -euo pipefail

# Quick smoke-test script for rug-check-bot
export OPENAI_API_KEY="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"
export OPENAI_BASE_URL="https://gateway.llm-proxy-va.workers.dev/v1"
export OPENAI_MODEL="gpt-4o"

curl -sS "$OPENAI_BASE_URL/chat/completions" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"'"$OPENAI_MODEL"'","messages":[{"role":"user","content":"ping"}]}'