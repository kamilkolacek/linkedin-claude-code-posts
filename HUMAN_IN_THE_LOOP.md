# Human-in-the-Loop Policy: LinkedIn Claude Code Posts

## Purpose

This document says where a person must review or approve work in this repo, and what the agent must never do on its own.

## Scope

The post generator (`python -m src.agent`) and the terminal screenshot renderer. Both write files to `posts/YYYY-MM-DD-<slug>/` (`post.txt` and `screenshot.png`).

## Decision authority

| Decision | Agent alone? | Human required |
|---|---|---|
| Pick the next unused command and draft the post text | Yes | Author reviews |
| Render the terminal screenshot | Yes | Author checks it matches the command |
| Edit the post wording | No | Author |
| Publish the post to LinkedIn | No | Author, manually |

## What the agent must never do autonomously

1. Publish or schedule a post on LinkedIn. The agent only writes files; copying and posting is a manual step.
2. Present a command's behavior as fact without the author checking it against current Claude Code behavior.
3. Overwrite or delete posts the author has already edited or published.

## Human review checkpoints

- [ ] Read `post.txt` in full before posting; fix any claim about a command you have not verified.
- [ ] Check `screenshot.png` shows the intended command and nothing sensitive.
- [ ] Post manually, then keep the saved folder as the record.

## Escalation

If the agent drafts something inaccurate or off-brand, do not post it. Edit or regenerate it, and note the problem in `CHANGELOG.md` if it points to a prompt fix.
