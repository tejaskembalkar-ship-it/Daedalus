# Hermes Agent

**A self-improving AI agent with a built-in learning loop.** It creates skills from experience, improves them during use, persists knowledge across sessions, searches its own past conversations, and builds a deepening model of context over time. It runs on a small VPS, a GPU cluster, or serverless infrastructure that costs almost nothing when idle, and it is not tied to a single laptop.

Use any model and provider you want, including OpenAI, Anthropic, or your own endpoint. Switch with `hermes model`, no code changes, no lock-in.

| Capability | What it gives you |
|---|---|
| **A real terminal interface** | Full TUI with multiline editing, slash-command autocomplete, conversation history, interrupt-and-redirect, and streaming tool output. |
| **A closed learning loop** | Agent-curated memory with periodic nudges. Autonomous skill creation after complex tasks. Skills self-improve during use. Full-text session search with summarization for cross-session recall. Compatible with the [agentskills.io](https://agentskills.io) open standard. |
| **Scheduled automations** | Built-in cron scheduler. Daily reports, nightly backups, weekly audits, all in natural language, running unattended. |
| **Delegates and parallelizes** | Spawn isolated subagents for parallel workstreams. Write Python scripts that call tools via RPC, collapsing multi-step pipelines into single turns. |
| **Runs anywhere** | Multiple terminal backends: local, Docker, SSH, and serverless. The agent's environment can hibernate when idle and wake on demand. |

---

## Avalara GTM Engineering Use Case

Hermes Agent is the **reusable, self-improving sales agent runtime** for Avalara GTM engineering. Where a one-off prompt forgets everything between sessions, Hermes remembers and gets better with every account it works.

| GTM need | How Hermes delivers | Business result |
|---|---|---|
| An agent that improves instead of repeating mistakes | Closed learning loop creates and refines skills from real reps' workflows | The longer the team uses it, the better the qualification and outreach get |
| A shared skill library every rep's agent can draw from | SKILL.md standard skills are versioned and reusable across the team | Best practices (objection handling, discovery, email formulas) scale to the whole org |
| Unattended GTM operations | Built-in cron scheduler runs daily list-building, lead re-engagement, and reporting | A 7am pipeline of qualified accounts with no manual effort |
| Cross-session account memory | Persistent memory and session search recall prior context on any account | The agent never re-researches what it already knows; reps pick up where they left off |
| Parallel account research | Isolated subagents run multiple workstreams at once | Research and qualification scale without a linear time cost |

**Net impact for Avalara:** a durable GTM agent platform, not a disposable prompt. It compounds in value as the team uses it, turns individual rep knowledge into shared org skills, and runs routine prospecting unattended so reps spend time on conversations, not list hygiene.

---

## Quick Install

### Linux, macOS, WSL2

```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
```

### Windows (native, PowerShell)

> Native Windows runs Hermes without WSL. CLI, gateway, TUI, and tools all work natively. If you'd rather use WSL2, the Linux/macOS one-liner above works there too.

Run this in PowerShell:

```powershell
iex (irm https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.ps1)
```

The installer handles everything: uv, Python 3.11, Node.js, ripgrep, ffmpeg, and a portable Git Bash (unpacked to `%LOCALAPPDATA%\hermes\git`, no admin required, completely isolated from any system Git install). If you already have Git installed, the installer detects it and uses that instead.

After installation:

```bash
source ~/.bashrc    # reload shell (or: source ~/.zshrc)
hermes              # start chatting!
```

---

## Getting Started

```bash
hermes              # Interactive CLI — start a conversation
hermes model        # Choose your LLM provider and model
hermes tools        # Configure which tools are enabled
hermes config set   # Set individual config values
hermes gateway      # Start the messaging gateway
hermes setup        # Run the full setup wizard (configures everything at once)
hermes update       # Update to the latest version
hermes doctor       # Diagnose any issues
```

---

## CLI Quick Reference

Hermes has two entry points: start the terminal UI with `hermes`, or run the gateway. Once you're in a conversation, slash commands are shared across both interfaces.

| Action                         | Command                                       |
| ------------------------------ | --------------------------------------------- |
| Start chatting                 | `hermes`                                      |
| Start fresh conversation       | `/new` or `/reset`                            |
| Change model                   | `/model [provider:model]`                     |
| Set a personality              | `/personality [name]`                         |
| Retry or undo the last turn    | `/retry`, `/undo`                             |
| Compress context / check usage | `/compress`, `/usage`, `/insights [--days N]` |
| Browse skills                  | `/skills` or `/<skill-name>`                  |
| Interrupt current work         | `Ctrl+C` or send a new message                |

---

## Contributing (internal)

Quick start for contributors, clone and go with `setup-hermes.sh`:

```bash
git clone <your-internal-remote>/hermes-agent.git
cd hermes-agent
./setup-hermes.sh     # installs uv, creates venv, installs .[all], symlinks ~/.local/bin/hermes
./hermes              # auto-detects the venv, no need to `source` first
```

Manual path (equivalent to the above):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv .venv --python 3.11
source .venv/bin/activate
uv pip install -e ".[all,dev]"
scripts/run_tests.sh
```

---

## License

MIT, see [LICENSE](LICENSE).
