# Hermes Agent — Self-Improving Sales Agent Runtime

> **Internal Avalara GTM Engineering — Business Case**
> Audience: Sales Ops & GTM Leadership · One of four repositories in the Avalara GTM agent platform

---

## Executive summary

Hermes is the **durable, self-improving runtime** that the Avalara sales agent runs on. A one-off prompt forgets everything between sessions and never gets better. Hermes remembers every account, creates and refines skills from real workflows, searches its own past conversations, and runs scheduled automations unattended on infrastructure that costs almost nothing when idle.

In plain terms: **Hermes is what turns the sales agent from a disposable chat into a teammate that compounds in value the more the team uses it** — and runs routine prospecting at 7am without anyone touching it.

---

## What it does, what we achieve, and the benefit to Avalara

| Capability | What it does | Benefit to Avalara |
|---|---|---|
| **Closed learning loop** | Creates and improves skills from real rep workflows | Qualification and outreach quality rises the longer the team uses it |
| **Shared skill library** | Skills (objection handling, discovery, email formulas) are versioned and reusable | Best practices scale from one top rep to the whole org |
| **Scheduled automations** | Built-in cron runs daily list-building, lead re-engagement, and reporting | A 7am pipeline of qualified accounts with no manual effort |
| **Cross-session memory** | Recalls prior context on any account | The agent never re-researches; reps pick up where they left off |
| **Parallel subagents** | Runs multiple research workstreams at once | Account research scales without a linear time cost |
| **Model-agnostic** | Use OpenAI, Anthropic, or an internal endpoint | No vendor lock-in; switch models with one command |

---

## Productivity & revenue impact

Hermes is the **scale-and-compounding multiplier** — it makes the platform's per-rep gains repeatable across the whole team, around the clock.

| Lever | Manual baseline | With Hermes | Impact |
|---|---|---|---|
| Routine prospecting (list-building, re-engagement, reporting) | Hours of rep/manager time daily | Runs unattended on a schedule | Reps redeploy time into live selling conversations |
| Knowledge retention | Lost between sessions and reps | Persisted and shared as skills | The platform gets measurably better every week |
| Account memory | Re-researched repeatedly | Recalled instantly | Less duplicated work, faster cycle time |
| Coverage | Limited to a rep's working hours | 24/7 scheduled automations | More qualified accounts surfaced per week |

**Net effect:** Hermes takes the **~$79K–$119K per-rep/year incremental new-business bookings** the GTM-project engine targets and makes it (a) repeatable across every rep, (b) compounding over time as skills improve, and (c) partly automated so it runs even when reps are asleep.

> **Model basis** (Avalara internal, FY25–FY26 via Glean): new-business ASP ~$11K, Stage 1→Closed-Won win rate ~30%, MQL→SQL conversion 53%. Conservative planning figures built on Avalara's real ratios, not booked results.

---

## Where it fits in the system

```
Scrapling (research) → GTM-project (qualify + write) → hermes-agent (run + learn) → ECC (govern + improve)
```

Hermes is the engine room: it runs the motion, remembers everything, learns from what works, and executes scheduled automations unattended.

---

# Technical documentation

A self-improving AI agent with a built-in learning loop. It creates skills from experience, improves them during use, persists knowledge across sessions, searches its own past conversations, and builds a deepening model of context over time. It runs on a small VPS, a GPU cluster, or serverless infrastructure that costs almost nothing when idle, and it is not tied to a single laptop.

Use any model and provider you want, including OpenAI, Anthropic, or your own endpoint. Switch with `hermes model`, no code changes, no lock-in.

| Capability | What it gives you |
|---|---|
| **A real terminal interface** | Full TUI with multiline editing, slash-command autocomplete, conversation history, interrupt-and-redirect, and streaming tool output. |
| **A closed learning loop** | Agent-curated memory with periodic nudges. Autonomous skill creation after complex tasks. Skills self-improve during use. Full-text session search with summarization for cross-session recall. |
| **Scheduled automations** | Built-in cron scheduler. Daily reports, nightly backups, weekly audits, all in natural language, running unattended. |
| **Delegates and parallelizes** | Spawn isolated subagents for parallel workstreams. Write Python scripts that call tools via RPC, collapsing multi-step pipelines into single turns. |
| **Runs anywhere** | Multiple terminal backends: local, Docker, SSH, and serverless. The agent's environment can hibernate when idle and wake on demand. |

## Quick Install

### Linux, macOS, WSL2

```bash
curl -fsSL <your-internal-remote>/hermes-agent/main/scripts/install.sh | bash
```

### Windows (native, PowerShell)

> Native Windows runs Hermes without WSL. CLI, gateway, TUI, and tools all work natively. If you'd rather use WSL2, the Linux/macOS one-liner above works there too.

Run this in PowerShell:

```powershell
iex (irm <your-internal-remote>/hermes-agent/main/scripts/install.ps1)
```

The installer handles everything: uv, Python 3.11, Node.js, ripgrep, ffmpeg, and a portable Git Bash (unpacked to `%LOCALAPPDATA%\hermes\git`, no admin required, completely isolated from any system Git install). If you already have Git installed, the installer detects it and uses that instead.

After installation:

```bash
source ~/.bashrc    # reload shell (or: source ~/.zshrc)
hermes              # start chatting!
```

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

## License

MIT, see [LICENSE](LICENSE).
