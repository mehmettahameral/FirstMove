---
module: jira
category: work-tracking
claude_connector: "Atlassian"
codex_mcp: atlassian
---

# Jira

Ticket movement the user owns, is blocking, or is blocked by.

## Fetch
Run these JQL queries (override with `jql_mine` and `projects`):
- Mine, open: `assignee = currentUser() AND resolution = Unresolved ORDER BY priority DESC, updated DESC`
- Changed recently: `assignee = currentUser() AND updated >= -1d`
- Waiting on me: `(reporter = currentUser() OR watcher = currentUser()) AND status changed to ("In Review", "Blocked") after -1d`
- Due soon: `assignee = currentUser() AND due <= 2d AND resolution = Unresolved`
- Current sprint end date for `projects`, if a sprint is active.

## Signal
1. A ticket due today or overdue: `must_do`.
2. A ticket assigned to the user that blocks another ticket: `must_do`, `priority: high`.
3. A ticket the user owns moved to Blocked, or sat in Blocked for 3+ days: `work_tracking`, memory *At Risk*.
4. A comment that mentions the user with a question: `needs_response`.
5. Sprint ends within 2 working days with the user's tickets not done: Headline candidate.

## Noise
Field changes with no status, assignee, or due-date change; tickets in Done; bulk updates by automation.

## Maps to
`items[]` with `id: jira:<KEY-123>`. The ticket key is the main join key for cross-source linking (PR titles, branches, emails, chat, meeting titles).

## Activity (for standup)
Tickets the user moved or closed in the standup period: `status CHANGED BY currentUser() DURING ("<from>", "<to>")`, plus tickets the user created or commented on with a decision. Kind: `tickets`.

## Settings
`jql_mine` (string), `projects` (list of project keys), `blocked_status` (default `"Blocked"`).

## Setup questions
- Which Jira projects matter to you?
- What is your "blocked" status called?

## Fallback
`status: failed` with the error.
