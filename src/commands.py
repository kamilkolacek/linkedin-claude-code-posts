"""
Curated list of Claude Code commands ranked by usefulness and real-world impact.
Lower rank = higher priority for selection.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Command:
    slug: str
    name: str
    rank: int
    category: str
    short_description: str
    invocation: str
    example_output: str
    linkedin_hook: str
    impact_reason: str
    model_note: Optional[str] = None


COMMANDS: list[Command] = [
    Command(
        slug="compact",
        name="/compact",
        rank=1,
        category="tokens",
        short_description="Compress conversation history to save tokens and extend your working session.",
        invocation="/compact",
        example_output=(
            "Compacting conversation...\n"
            "Summarized 47 messages into 612 tokens.\n"
            "Context window: 8% used (was 71%)"
        ),
        linkedin_hook="Running out of context mid-task? One command reclaims 90% of your window.",
        impact_reason="Directly extends session length and reduces cost on every long task.",
    ),
    Command(
        slug="resume",
        name="--resume",
        rank=2,
        category="productivity",
        short_description="Resume your most recent Claude Code session exactly where you left off.",
        invocation="claude --resume",
        example_output=(
            "Resuming session from 2 hours ago...\n"
            "Last task: Refactoring auth middleware in users/auth.py\n"
            "Restoring context (23 messages)... done."
        ),
        linkedin_hook="Closed your terminal by accident? Claude Code remembers everything.",
        impact_reason="Eliminates the painful re-explanation every developer dreads.",
    ),
    Command(
        slug="continue",
        name="--continue",
        rank=3,
        category="productivity",
        short_description="Jump straight back into your last session without any prompting.",
        invocation="claude --continue",
        example_output=(
            "Continuing last session...\n"
            "Context: Adding pagination to /api/users endpoint\n"
            "> "
        ),
        linkedin_hook="One flag. Zero re-explaining. Back to work instantly.",
        impact_reason="Fastest way back into flow state after any interruption.",
    ),
    Command(
        slug="cost",
        name="/cost",
        rank=4,
        category="tokens",
        short_description="See exactly how many tokens and dollars the current session has consumed.",
        invocation="/cost",
        example_output=(
            "Session token usage:\n"
            "  Input:  42,831 tokens  ($0.13)\n"
            "  Output:  8,204 tokens  ($0.12)\n"
            "  Cache hits: 31,200 tokens  ($0.02)\n"
            "  Total: $0.27"
        ),
        linkedin_hook="Do you actually know what your Claude Code sessions cost? This shows you.",
        impact_reason="Spending visibility drives smarter prompt habits and model selection.",
        model_note="Cache hits tracked separately — use with Sonnet 4.6 for best cost/quality ratio.",
    ),
    Command(
        slug="model-switch",
        name="/model",
        rank=5,
        category="models",
        short_description="Switch between Sonnet 4.6 and Opus 4.8 mid-session without restarting.",
        invocation="/model claude-opus-4-8",
        example_output=(
            "Switched model: claude-sonnet-4-6 -> claude-opus-4-8\n"
            "Next message will use Opus 4.8.\n"
            "Tip: use /model claude-sonnet-4-6 to switch back."
        ),
        linkedin_hook="Use Sonnet for the grind, Opus for the hard problems. No restart needed.",
        impact_reason="Lets you optimize cost vs. quality dynamically within a single session.",
        model_note="Opus 4.8 for architecture decisions; Sonnet 4.6 for implementation.",
    ),
    Command(
        slug="hooks",
        name="Hooks (PostToolUse)",
        rank=6,
        category="automation",
        short_description="Auto-run shell commands after any Claude tool call — linting, formatting, notifications.",
        invocation='hooks config: {"PostToolUse": [{"command": "npm run lint"}]}',
        example_output=(
            "[Hook: PostToolUse] Running npm run lint...\n"
            "  3 files checked, 0 errors.\n"
            "[Hook] Done in 0.8s"
        ),
        linkedin_hook="Claude writes the code. Your hooks enforce the standards automatically.",
        impact_reason="Eliminates an entire class of review feedback by enforcing rules at write time.",
    ),
    Command(
        slug="allowed-tools",
        name="--allowedTools",
        rank=7,
        category="productivity",
        short_description="Restrict Claude to a specific set of tools for focused, safe sessions.",
        invocation='claude --allowedTools "Read,Edit,Bash"',
        example_output=(
            "Session started with restricted toolset.\n"
            "Allowed: Read, Edit, Bash\n"
            "Blocked: WebSearch, WebFetch, Write (new files)"
        ),
        linkedin_hook="Give Claude exactly the tools the job needs. Nothing more.",
        impact_reason="Reduces blast radius on sensitive codebases and speeds up focused tasks.",
    ),
    Command(
        slug="add-dir",
        name="--add-dir",
        rank=8,
        category="productivity",
        short_description="Add extra directories to Claude's context beyond the current working directory.",
        invocation="claude --add-dir ../shared-lib --add-dir ../config",
        example_output=(
            "Context directories:\n"
            "  /projects/my-app       (primary)\n"
            "  /projects/shared-lib   (added)\n"
            "  /projects/config       (added)\n"
            "Ready."
        ),
        linkedin_hook="Multi-repo monorepo? Claude can see all of it at once.",
        impact_reason="Critical for microservice and monorepo workflows — no more copy-pasting cross-repo context.",
    ),
    Command(
        slug="output-format-json",
        name="--output-format json",
        rank=9,
        category="productivity",
        short_description="Output Claude's full response as structured JSON — perfect for scripting and pipelines.",
        invocation='echo "List all TODO comments" | claude --output-format json',
        example_output=(
            '{\n'
            '  "role": "assistant",\n'
            '  "content": "Found 4 TODO comments:\\n...",\n'
            '  "stop_reason": "end_turn",\n'
            '  "usage": {"input_tokens": 1840, "output_tokens": 312}\n'
            '}'
        ),
        linkedin_hook="Claude as a CLI tool in your pipeline: structured output, zero parsing hassle.",
        impact_reason="Enables Claude Code as a composable Unix-style tool in automated scripts.",
    ),
    Command(
        slug="mcp-server",
        name="MCP Server integration",
        rank=10,
        category="automation",
        short_description="Connect Claude Code to any external tool via MCP — databases, APIs, calendars, and more.",
        invocation="claude mcp add postgres-server npx @modelcontextprotocol/server-postgres",
        example_output=(
            "MCP server added: postgres-server\n"
            "Tools available: query_database, list_tables, describe_schema\n"
            "Claude can now query your Postgres instance directly."
        ),
        linkedin_hook="Claude Code + MCP = your entire toolchain in one conversation.",
        impact_reason="Unlocks an entire ecosystem of real-world integrations without writing glue code.",
    ),
    Command(
        slug="print-mode",
        name="--print / -p",
        rank=11,
        category="productivity",
        short_description="Run Claude non-interactively and print the result to stdout — ideal for scripts.",
        invocation='claude -p "Summarize the changes in git diff" --output-format text',
        example_output=(
            "3 files changed. Auth middleware refactored to use JWT RS256.\n"
            "Removed legacy session cookie handler.\n"
            "Added token refresh endpoint at /api/auth/refresh."
        ),
        linkedin_hook="Claude Code in a shell script: one line, immediate output, no interaction needed.",
        impact_reason="The gateway to automating code review, summaries, and analysis in CI pipelines.",
    ),
    Command(
        slug="clear",
        name="/clear",
        rank=12,
        category="tokens",
        short_description="Wipe the conversation history and start fresh with zero context overhead.",
        invocation="/clear",
        example_output=(
            "Conversation cleared.\n"
            "Context window: 0% used.\n"
            "Starting fresh."
        ),
        linkedin_hook="Context window getting noisy? Hard reset in one command.",
        impact_reason="Fastest fix when accumulated context is steering Claude in the wrong direction.",
    ),
    Command(
        slug="claude-md",
        name="CLAUDE.md",
        rank=13,
        category="productivity",
        short_description="Persistent project instructions Claude reads automatically on every session start.",
        invocation="# CLAUDE.md\nAlways use TypeScript strict mode.\nRun `npm test` before any commit.",
        example_output=(
            "Reading CLAUDE.md...\n"
            "Project rules loaded:\n"
            "  - TypeScript strict mode enforced\n"
            "  - Tests required before commit\n"
            "Ready."
        ),
        linkedin_hook="Stop re-explaining your project rules every session. Write them once.",
        impact_reason="The single highest-leverage setup step for any project using Claude Code regularly.",
    ),
    Command(
        slug="think",
        name="think / think hard",
        rank=14,
        category="models",
        short_description="Ask Claude to use extended thinking before answering complex architectural questions.",
        invocation='claude -p "think hard about the best database schema for multi-tenant billing"',
        example_output=(
            "[Thinking...]\n"
            "Considering: row-level tenancy vs schema-per-tenant vs database-per-tenant...\n"
            "Evaluating query isolation, migration complexity, and cost at scale...\n"
            "Recommendation: schema-per-tenant for <500 tenants, row-level above that."
        ),
        linkedin_hook="For hard problems, tell Claude to actually think. The difference is real.",
        impact_reason="Extended thinking mode unlocks qualitatively better reasoning on architecture and design.",
        model_note="Best with Opus 4.8 for maximum reasoning depth.",
    ),
    Command(
        slug="dangerously-skip-permissions",
        name="--dangerously-skip-permissions",
        rank=15,
        category="automation",
        short_description="Run Claude fully autonomously in a sandboxed environment with no permission prompts.",
        invocation="claude --dangerously-skip-permissions -p 'scaffold a REST API with tests'",
        example_output=(
            "[Auto mode] Creating project structure...\n"
            "[Auto mode] Writing src/index.ts...\n"
            "[Auto mode] Writing tests/api.test.ts...\n"
            "[Auto mode] Running npm test... 12 passed.\n"
            "Done. No prompts required."
        ),
        linkedin_hook="Full autonomy mode for Claude in Docker or CI. Build entire features unattended.",
        impact_reason="Enables true hands-off code generation pipelines — the future of automated development.",
    ),
    Command(
        slug="vim-mode",
        name="Vim keybindings",
        rank=16,
        category="productivity",
        short_description="Enable Vim-style keybindings in the Claude Code prompt for faster editing.",
        invocation="/vim",
        example_output=(
            "Vim mode enabled.\n"
            "ESC: normal mode | i: insert | dd: delete line\n"
            "Navigate and edit prompts with full Vim bindings."
        ),
        linkedin_hook="Vim users: Claude Code has your keybindings. You never had to leave.",
        impact_reason="Removes the friction for power users who live in the terminal.",
    ),
    Command(
        slug="memory",
        name="/memory",
        rank=17,
        category="productivity",
        short_description="View and manage Claude's persistent memory that carries across all sessions.",
        invocation="/memory",
        example_output=(
            "Persistent memory (4 entries):\n"
            "  [user] Prefers functional programming patterns\n"
            "  [project] API uses Bearer token auth\n"
            "  [feedback] Never use var, always const/let\n"
            "  [project] Deploy target: AWS Lambda"
        ),
        linkedin_hook="Claude remembers your preferences, your stack, your rules. Permanently.",
        impact_reason="Compounds value over time — the longer you use it, the smarter every session becomes.",
    ),
    Command(
        slug="status-line",
        name="Status line config",
        rank=18,
        category="productivity",
        short_description="Customize the Claude Code terminal status bar to show tokens, model, and cost at a glance.",
        invocation='claude config set statusLine "tokens+cost+model"',
        example_output=(
            "Status line updated.\n"
            "Now showing: [Sonnet 4.6 | 12,430 tokens | $0.04]\n"
            "Visible on every response."
        ),
        linkedin_hook="Know your model, tokens, and cost on every single response. No surprises.",
        impact_reason="Persistent spend and model visibility changes how you manage sessions.",
    ),
    Command(
        slug="init",
        name="/init",
        rank=19,
        category="productivity",
        short_description="Auto-generate a CLAUDE.md for any existing codebase in seconds.",
        invocation="/init",
        example_output=(
            "Analyzing codebase...\n"
            "Detected: TypeScript, React, Postgres, Jest\n"
            "Writing CLAUDE.md...\n"
            "Done. Review and commit CLAUDE.md to share with your team."
        ),
        linkedin_hook="Drop Claude into any repo and let /init do the onboarding in seconds.",
        impact_reason="Eliminates the manual work of writing project context — critical for team adoption.",
    ),
    Command(
        slug="bug-report",
        name="/bug",
        rank=20,
        category="productivity",
        short_description="File a Claude Code bug report directly from your terminal without leaving the session.",
        invocation="/bug",
        example_output=(
            "Bug report initiated.\n"
            "Attaching: session ID, last 10 tool calls, system info\n"
            "Opening: https://github.com/anthropics/claude-code/issues/new\n"
            "Pre-filled with your session context."
        ),
        linkedin_hook="Found a bug in Claude Code? One command reports it with full context attached.",
        impact_reason="Lowers the barrier to quality feedback, making the tool better for everyone.",
    ),
]


def get_next_command(used_slugs: list[str]) -> Command:
    available = [c for c in COMMANDS if c.slug not in used_slugs]
    if not available:
        raise ValueError("All commands have been used. Reset state.json to start over.")
    return sorted(available, key=lambda c: c.rank)[0]


def get_command_by_slug(slug: str) -> Command:
    for c in COMMANDS:
        if c.slug == slug:
            return c
    raise ValueError(f"Unknown command slug: {slug}")
