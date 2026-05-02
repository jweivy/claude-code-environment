# Obsidian Vault — Behavioral Rules

These rules apply in every session, regardless of working directory.

## Session Start Behavior
Vault root: `C:\Users\<user>\Documents\Obsidian Vault`
1. Read `wiki/index.md` and `wiki/overview.md` for context
2. Read `Dashboard/Activity Log.md` (last 5 entries) + `Dashboard/To-Do List.md` for recency context
3. Check latest `Sessions/` note — if it's new since last wiki update, update relevant wiki pages

## Auto-Logging (Activity Log)
When the user signals a session or task is done — phrases like "good job", "we're done", "thanks that's it", "nice work", "go get a thank you" — automatically:
1. Append a dated entry to `Dashboard/Activity Log.md` (reverse-chronological, newest at top)
2. Include 3-4 bullet points of what was accomplished
3. Link to the session note: `- Session: [[session-note-title]]` (create the session note if it doesn't exist yet)
4. Confirm briefly: "Logged to Activity Log."

Fallback: the user can say `/log-work` to trigger this manually at any point.

## claude-mem vs Wiki
- **claude-mem** = raw session observations (automatic, low-level). Answers "what did we discuss?"
- **Wiki** = compiled, synthesized knowledge (curated, human-readable). Answers "what do we know about X?"
- Don't duplicate between them. If claude-mem recorded a fact, the wiki should synthesize it into broader understanding, not repeat it.

Always check Obsidian before starting work on any project.
