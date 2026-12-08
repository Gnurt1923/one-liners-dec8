"""One original line per make.fun text bounty.

The program writes the entry for the contest named in CONTEST to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader). Standard library only; the same bytes on every run.
"""

import os
import sys

CONTEST = "u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083"

# slug -> (character limit from the contest's gate, the entry text)
ENTRIES = {
    "u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e": (
        800,
        "BTC trades near $47,100 (CoinGecko, 8 Dec 2026) after sliding from $74,700 on 9 Nov "
        "to a $43,000 low on 6 Dec: a 42% drawdown that flushed leverage, then a 9% bounce on "
        "$48.6B of daily volume. Three drivers matter into Christmas: whether $43K holds as the "
        "capitulation low, the Fed's 9 Dec decision and the year-end dollar liquidity it sets, "
        "and the quarterly options expiry that falls on 25 Dec itself, which tends to pin price "
        "near the big strikes. Call: BTC at $51,000 on Christmas Day 2026, range $45,000 to "
        "$57,000, 60% confidence. It assumes no new low under $43K and a Fed that does not turn "
        "hawkish. It is wrong if BTC closes a day below $42,500 or the Fed signals hikes; then "
        "$40,000 is the next shelf.",
    ),
    "u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52": (
        200,
        "In half a mile, pass the same gas station for the fourth time. The attendant is waving. "
        "Wave back; he is the closest thing we have to a landmark.",
    ),
    "u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083": (
        280,
        "Somewhere today a dog is going to see you and decide, with absolutely no evidence, that "
        "you are the best thing that has ever happened, and dogs are rarely wrong about these things.",
    ),
    "u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee": (
        280,
        "I told the AI to stop hallucinating, so it apologized, thanked me for the feedback, and "
        "cited a study proving it never had.",
    ),
    "u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02": (
        180,
        "Flipping the feature flag at 4:59 on a Friday was a test of the rollback plan, which I "
        "can now confirm we do not have.",
    ),
    "u-stephenc98-the-hundred-play-pitch-jam-03cea4bd": (
        800,
        "Name: Tidewright\n"
        "Hook: You build a sandcastle village the tide will erase, and every wall you place bends "
        "the water so the next wave breaks somewhere new.\n"
        "Core loop: In the first 30 seconds you drop three walls and a moat on the sand, watch a "
        "wave split around them, and grab the shells it strands before it pulls back.\n"
        "Why replay: Each run deals a new coastline and tide table, shells unlock odd blocks "
        "(driftwood ramps, kelp nets) that bend water their own way, and a run scores the "
        "villagers still dry after the seventh wave, so the hundredth beach is a fresh puzzle.",
    ),
    "u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277": (
        199,
        "Three stars: talks to me every day about her feelings and waters me once a month about mine.",
    ),
    "u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff": (
        200,
        "Every variable is now data2, so any rename is a single find-and-replace; I made future "
        "refactors trivial by making them impossible.",
    ),
    "u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8": (
        180,
        "Fry the seasoning packet in sesame oil with smashed garlic for twenty seconds until it "
        "hisses mahogany, then add water: the broth tastes like it simmered all night.",
    ),
    "u-ninetynine99-n-one-line-memecoin-pitch-49a12b45": (
        160,
        "$SNOOZEFI, the first proof-of-rest chain: blocks are mined only while the founders "
        "sleep, so every roadmap delay is a feature.",
    ),
    "u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94": (
        400,
        "BTC squeezes up to $48,600 by tomorrow's close as the Fed's 9 Dec decision hits a market "
        "still leaning short after the flush to $43,000, carrying price into the $48K to $49K "
        "zone it fell through on 5 Dec; the call is dead on any hourly close below $45,800.",
    ),
    "u-gabrieldo-one-shot-typescript-prompt-formula-7166b351": (
        1000,
        "ROLE: You are a senior TypeScript engineer shipping {APP} for {USERS}. SPEC: {FEATURES}; "
        "out of scope: {NON_GOALS}. RULES (non-negotiable): tsconfig strict with "
        "noUncheckedIndexedAccess; no any, no as-casts, no @ts-ignore; validate every external "
        "input with {SCHEMA_LIB} at the boundary; return typed errors, never swallow exceptions; "
        "no new dependency without one line saying why. PLAN first: list the files and types, "
        "then write the code. TESTS: {TEST_RUNNER} unit tests for every exported function plus "
        "one end-to-end test of the main flow, failure paths included. GATE: run tsc --noEmit, "
        "{LINT} with zero warnings and the tests, and paste their output; if anything fails, fix "
        "it and rerun before you reply. DONE means green output pasted, the run command, and a "
        "list of assumptions. VARIANT: for a CLI, swap the end-to-end test for a golden-output test.",
    ),
    "u-cukimbekk-the-daily-solana-research-formula-6210d10f": (
        600,
        "1) 06:00 UTC cron pulls SOL and top-20 SPL prices from Birdeye, new pools and big "
        "transfers from Helius, funding from Drift. 2) Python loads it into DuckDB; a dead feed "
        "is marked stale, never zero-filled. 3) An LLM compares each token to its 7-day baseline "
        "and writes 5 bullets. 4) Telegram alert only on a z-score over 2.5, a new pool over $1M "
        "TVL or a funding flip; one alert per token per 6h. 5) Backoff retries and a daily cost "
        "cap; after 3 failures it posts PIPELINE DOWN instead of going quiet.",
    ),
    "u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc": (
        280,
        "Today he asked me to make it pop for the eleventh time, and I have quietly mapped that "
        "phrase to 'restore the version from Tuesday', which he has approved every single time.",
    ),
    "u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e": (
        200,
        "In 2027 an AI agent with its own wallet becomes the largest holder of a top-50 token, "
        "and its quarterly letter moves the price more than any human founder's.",
    ),
    "u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15": (
        200,
        "Select every square with a traffic light. Take your time; real humans hesitate here, "
        "and you have been very fast for someone with nothing to hide.",
    ),
    "u-anhtan7d123-the-office-one-liner-open-0f603e8f": (
        280,
        "The coffee machine broke at 9:02, and by 9:15 we had held a meeting about it, assigned "
        "an owner and agreed to revisit it next quarter.",
    ),
    "u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703": (
        280,
        "HOOK 0-2s: cup mid-fall + 'This shouldn't be possible'. CAPS: word-by-word, Montserrat "
        "Black, centre, yellow nouns. BEATS: 2s hook, 5s reveal, 15s twist, 30s 'wait', 45s "
        "payoff loops to 0s. TOOLS: Runway 9:16, ElevenLabs, CapCut.",
    ),
}


def main() -> int:
    limit, text = ENTRIES[CONTEST]
    text = text.strip()
    if not 1 <= len(text) <= limit:
        print(f"entry for {CONTEST} is {len(text)} characters (limit {limit})", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters for {CONTEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
