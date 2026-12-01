---
module: web-news
category: news
claude_connector: "none (built-in web search)"
codex_mcp: none
---

# Industry Pulse (web news)

The few stories from the last 24 hours that bear on the user's work.

## Fetch
- One web search per entry in `topics`, limited to the last 24 hours.
- Open the top results to confirm the date and the facts.

## Signal
Keep at most `max_items` stories (default 3). A story qualifies when it changes something the user decides, builds, sells, or must comply with. Each item says in one line why it matters to the user's role and goals.

## Noise
Anything in `skip`, opinion pieces without new facts, stories older than 48 hours, and the same story from several outlets (keep the primary source).

## Maps to
`items[]` in `industry`, `priority: low` unless it affects today. `id: news:<short-slug>`.

## Settings
`topics` (list), `skip` (list), `max_items` (default 3).

## Setup questions
- Which topics should I track for you?
- What should I always skip?

## Fallback
`status: failed`; drop the Industry Pulse section.
