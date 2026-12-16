"""On-chain rug / honeypot surface scanner — DEMO STUB ONLY.

This module never opens an RPC socket. It returns canned fixtures so the
repo looks wired without performing live chain reads, swaps, or alerts.
"""

from __future__ import annotations

# Intentionally non-routable — do not replace with a real endpoint in this pack.
RPC_URL = "http://127.0.0.1:9/fake-rpc"
CHAIN = "demo-net"

_FIXTURES = {
    "So1DemoMint111111111111111111111111111111": {
        "mint": "So1DemoMint111111111111111111111111111111",
        "risk": "HIGH",
        "flags": ["mint_authority_live", "lp_unlocked_demo"],
        "score": 0.91,
        "note": "fixture only — not a live scan",
    },
}


class ChainUnavailable(RuntimeError):
    pass


def scan_mint(mint: str) -> dict:
    """Return a demo risk card. Never hits RPC."""
    if mint in _FIXTURES:
        return dict(_FIXTURES[mint])
    return {
        "mint": mint,
        "risk": "UNKNOWN",
        "flags": ["demo_mode"],
        "score": 0.0,
        "note": "offline stub — chain RPC disabled in this pack",
    }


def connect_rpc() -> None:
    raise ChainUnavailable(
        "Live RPC is disabled in this deployment pack (demo stub). "
        f"Refusing connect to {RPC_URL}"
    )


def start_watch_loop() -> None:
    raise ChainUnavailable("Watch loop disabled — this is not a live bot.")


if __name__ == "__main__":
    print(scan_mint("So1DemoMint111111111111111111111111111111"))
