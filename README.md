# Daedalus — Self-Improving AI Agent Runtime

**A durable, self-improving agent runtime with cross-session memory, skill creation, and scheduled automations.**

Built and maintained by Tejas Kembalkar.

## What it does

Daedalus (Hermes Agent) is a durable, self-improving AI agent runtime. A one-off prompt forgets everything between sessions and never gets better. Daedalus remembers context across sessions, creates and refines skills from real workflows, searches its own past conversations, and runs scheduled automations unattended on infrastructure that costs almost nothing when idle.

In plain terms: **Daedalus turns a disposable chat into a teammate that compounds in value the more you use it**, and can run routine workflows on a schedule without manual intervention.

## Key features

| Capability | What it does |
|---|---|
| **Closed learning loop** | Creates and improves skills from real workflows |
| **Shared skill library** | Skills are versioned, reusable, and improve over time |
| **Scheduled automations** | Built-in cron runs list-building, re-engagement, and reporting unattended |
| **Cross-session memory** | Recalls prior context on any task or account |
| **Parallel subagents** | Runs multiple research workstreams at once |
| **Model-agnostic** | Use OpenAI, Anthropic, or your own endpoint; switch models with one command |

## Architecture

```
Research → Orchestration → Daedalus (run + learn) → Governance
```

Daedalus is the engine room: it runs workflows, remembers everything, learns from what works, and executes scheduled automations unattended.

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
curl -fsSL https://github.com/tejaskembalkar-ship-it/Daedalus/raw/main/scripts/install.sh | bash
```

### Windows (native, PowerShell)

> Native Windows runs Hermes without WSL. CLI, gateway, TUI, and tools all work natively. If you'd rather use WSL2, the Linux/macOS one-liner above works there too.

Run this in PowerShell:

```powershell
iex (irm https://github.com/tejaskembalkar-ship-it/Daedalus/raw/main/scripts/install.ps1)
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

## Contributing

Quick start for contributors, clone and go with `setup-hermes.sh`:

```bash
git clone https://github.com/tejaskembalkar-ship-it/Daedalus.git
cd Daedalus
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

## Credits / Attribution

Daedalus is derived from [Hermes Agent](https://github.com/NousResearch/hermes-agent) by Nous Research. See [LICENSE](LICENSE) for license terms.

## License

MIT, see [LICENSE](LICENSE).
