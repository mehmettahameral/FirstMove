---
module: github
category: work-tracking
claude_connector: "GitHub"
codex_mcp: github
---

# GitHub

The user's code review queue and their own PRs that need action.

## Fetch
Across `repos` (or all repos the user can see when empty):
- PRs requesting the user's review: `is:pr is:open review-requested:@me`
- The user's open PRs: `is:pr is:open author:@me`, with review state and CI status.
- Issues assigned to the user and updated in the window: `is:issue is:open assignee:@me updated:>=<yesterday>`
- Mentions: `is:open mentions:@me updated:>=<yesterday>`

## Signal
1. A review request blocking a release or a VIP's work, or linked to a `must_do` Jira ticket: `must_do`, `priority: high`.
2. Other review requests, oldest first: `needs_response` with `waiting_since` set to the request time.
3. The user's PR with requested changes or failing CI: `work_tracking`.
4. The user's PR approved and mergeable: `work_tracking`, offer "Merge after you confirm".
5. Any PR with no activity for `stale_pr_days`: `work_tracking`.

## Noise
Dependabot and other bot PRs (unless the user lists them in `include_bots`), draft PRs by others, PRs in archived repos.

## Maps to
`items[]` with `id: github:<owner>/<repo>#<number>`. Extract Jira keys from title and branch name and merge with the Jira item.

## Activity (for standup)
Authored by the user in the standup period: commits pushed (`author:@me`), PRs opened, merged (`is:pr is:merged author:@me merged:<from>..<to>`), and reviews submitted (`is:pr reviewed-by:@me updated:<from>..<to>`; keep only reviews the user submitted in the period). Kinds: `code`, `reviews`.

## Settings
`repos` (list of `owner/repo`), `stale_pr_days` (default 3), `include_bots` (default false).

## Setup questions
- Which repos should I watch? Leave empty for all of them.

## Fallback
`status: failed` with the error.
