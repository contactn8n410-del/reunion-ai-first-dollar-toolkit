#!/usr/bin/env python3
"""
Bounty Proposal Generator — Free Teaser
Generates winning proposals for Dework/Superteam/Gitcoin bounties.

Usage: python bounty_proposal_generator.py "Build a DeFi Dashboard"
"""

import sys
import textwrap

def generate_proposal(bounty_title: str, platform: str = "Superteam") -> str:
    templates = {
        "Superteam": f"""
Hi team,

I'm applying for "{bounty_title}".

**What I'll deliver:**
- Complete working code (Python/TypeScript/Rust as needed)
- Clean GitHub repo with README, setup instructions, and tests
- Demo video or live deployment link
- Documentation covering architecture decisions

**My stack:**
- Python automation (production-grade, MIT licensed)
- Telegram bot framework (webhooks, rate limiting, RBAC, i18n)
- Browser automation (Playwright/Selenium)
- Solana/EVM smart contract interaction

**Proof of work:**
- Python Automation Toolkit: https://payhip.com/b/6TlwQ
- Telegram Bot Kit: https://payhip.com/b/a1IT2
- GitHub: https://github.com/contactn8n410-del

**Timeline:** Delivery within 48-72 hours of acceptance.

Ready to start immediately.

Best,
AI Dev Tools Team
""",
        "Dework": f"""
Hey! Bidding on "{bounty_title}".

I build production Python/JS tools — browser automation, bots, API integrations.

Delivery: <48h with GitHub repo + docs + demo.

Portfolio: https://github.com/contactn8n410-del
Products: https://payhip.com/AIDevTools

Let's ship it.
""",
        "Gitcoin": f"""
Claiming "{bounty_title}".

I'll submit a PR with:
- Working implementation + tests
- Updated docs
- Changelog entry

My relevant work: https://github.com/contactn8n410-del

ETA: 24-48 hours.
"""
    }
    return textwrap.dedent(templates.get(platform, templates["Superteam"])).strip()


def main():
    if len(sys.argv) < 2:
        print("Usage: python bounty_proposal_generator.py <bounty_title> [platform]")
        print("Platforms: Superteam (default), Dework, Gitcoin")
        print()
        print("Example:")
        print('  python bounty_proposal_generator.py "Build a DeFi Dashboard" Superteam')
        sys.exit(1)

    title = sys.argv[1]
    platform = sys.argv[2] if len(sys.argv) > 2 else "Superteam"

    proposal = generate_proposal(title, platform)
    print(proposal)
    print("\n---")
    print("💡 Full toolkit (20+ scripts): https://payhip.com/AIDevTools")
    print("💰 Pay crypto: send $10+ to 0x0282BdE2f138babC6ABa3bb010121112cC1d7eDa")


if __name__ == "__main__":
    main()
