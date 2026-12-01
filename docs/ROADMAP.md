# Roadmap and ideas

Contributions welcome. New integrations start from `plugins/firstmove/core/modules/_TEMPLATE.md`; new workflows start as a folder under `plugins/firstmove/skills/`.

## More integrations
| Module | Why it helps |
|---|---|
| Todoist / Microsoft To Do / Things | Turn extracted commitments into real tasks, after the user approves each one. |
| Linear / Asana / ClickUp | Work tracking for teams not on Jira. |
| Confluence / Google Drive | Docs to read for Atlassian and Google teams. |
| Zoom / Fireflies / Otter | Meeting notes where Granola and Teams transcripts are not used. |
| PagerDuty / Sentry / Datadog | An "overnight incidents" section for engineers on call. |
| Zendesk / Intercom | Escalations and VIP customer tickets. |
| Salesforce / Pipedrive | CRM for teams not on HubSpot. |
| Stripe / analytics | One metrics line for founders. |
| Calendly / booking tools | External meetings booked overnight, with prep. |

## More skills
| Skill | What it does |
|---|---|
| `meeting-prep` | A one-pager before each meeting: who, last contact, open threads, linked docs. |
| `end-of-day` | What got done, what slipped, tomorrow's First Move. Feeds *Keeps Slipping*. |
| `weekly-review` | Patterns, stale commitments, where the time went versus goals. |
| `follow-ups` | "I'll send it Friday" in any source becomes a tracked commitment. |
| `draft-queue` | Suggested replies saved as drafts in Gmail or Outlook, never sent. |
| `focus-guard` | Flags days with under 2 hours of focus time and suggests a meeting to move. |

## App
- Draft reply / Draft post buttons that call Claude directly from the installed app (today they copy a ready request).
- Week view that reads the last 7 embedded briefs.
- Notifications for meetings with prep notes, 10 minutes before.
