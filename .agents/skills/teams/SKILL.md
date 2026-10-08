---
name: teams
description: Use when a task needs Mihai's UBB Microsoft Teams — course announcements, channel posts, chats with teachers or colleagues, assignments and their files, meetings, or sending a Teams message. Covers the msteams-mcp tools, the course-to-team map, and re-login.
---

# Teams

The `teams` MCP server (`msteams-mcp@0.28.0`) runs as Mihai's UBB student
account through the Teams web session, so it sees exactly what he sees in
Teams. It is registered only for this repo. UBB blocks Microsoft Graph apps, so
don't try to replace it with a Graph-based server.

Without the MCP tools loaded (Codex, scripts), call the same tools through
`scripts/teams.py`:

```bash
T=.agents/skills/teams/scripts/teams.py
python3 -I $T teams_list_assignments '{"statusFilter":"active"}'
python3 -I $T teams_get_unread '{}' teams_get_activity '{"limit":20}'   # several calls, one login
```

## Course map

Teams returns channels by ID with an empty name, so read `courses.md` (next to
this file, gitignored) to go from a course folder to its team, `General`
channel and class ID. Teams from the bachelor's years are still joined; ignore
anything not in the map unless asked.

If `courses.md` is missing or a course has no team yet, rebuild it:
`teams_find_channel` with `{"query":"General","limit":50}` lists every joined
team with its `teamId` (= assignment `classId`) and `General` channel ID. Match
team names against the course folders' `README.md` titles. Courses with no
team so far stay listed as missing, so the next run checks again.

## Workflows

- **Catch up on a course** — `teams_get_thread` on its channel with `since` set
  to the last check (`order: "asc"` reads chronologically). Group replies under
  their `threadRootId`. Summarise announcements, deadlines and anything that
  changes the course `README.md` (room, schedule) and offer to update it.
- **What's new everywhere** — `teams_get_unread` for unread channels and chats,
  `teams_get_activity` for mentions and replies. Report master's courses first.
- **What's due** — `teams_list_assignments` (`active` by default, follow
  `nextLink`), keep the master's classes from the map, sort by due date.
- **Pull an assignment into the repo** — `teams_get_assignment` for the
  instructions and attachments, `teams_download_file` each file into the
  course folder (it never overwrites, so pick a free path). Write the brief and
  the due date into a short markdown file next to them.
- **Course files** — `teams_get_shared_files` on the channel, then
  `teams_download_file`.
- **Find something** — `teams_search` (operators in its description: `from:`,
  `sent:>=`, `is:Channels`, `hasattachment:true`). `in:<channel>` only works
  together with content words.
- **Meetings** — `teams_get_meetings` for the calendar, `teams_get_transcript`
  for a past meeting's transcript when one was recorded.

## Rules

- Reading is free. Don't pass `markRead: true` or call `teams_mark_read`
  unless asked: unread state is how Mihai tracks what he has seen.
- Anything others can see needs Mihai's go-ahead on the final text and target
  first: `teams_send_message`, edits, deletes, reactions, new group chats.
  Draft in his voice with `write-as-me`.
- `teams_submission_action` (`submit` / `unsubmit`) turns work in for real.
  Only on an explicit ask for that specific assignment.

## Session

`teams_status` shows token expiry. Tokens refresh on their own; when the
session is gone, `teams_login` (or `npx -y -p msteams-mcp@0.28.0 msteams
login`) opens Chrome for a normal Microsoft sign-in. If it then sits on
"Waiting for manual login" after Mihai has signed in, stop it and run login
again: the visible-browser check doesn't recognise `teams.cloud.microsoft` in
0.28.0, while the headless retry does and picks up the session. The session
lives in `~/.teams-mcp-server/`; never print or copy it.
