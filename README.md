# Daedalus

Self-improving runtime for the GTM platform: durable memory, skill creation, recovery loops, scheduled automations, and model-agnostic execution.

## Why Daedalus exists

Daedalus is the runtime layer behind the multi-repo GTM architecture.
It makes each cycle stronger over time by preserving context, learning from repeated workflows, and recovering from failures with shared memory.

## GTM platform role

| Repo | Role |
|---|---|
| Valkyrie | Signal research and extraction |
| Prometheus (formerly gtm-automation-engine) | Scout -> writer -> rep -> closer orchestration |
| Argus | Governance gates: compliance, verification, security |
| Daedalus | Runtime memory, self-healing, scheduling, and reusable skills |

## Core runtime capabilities

- Durable cross-session memory for all integrated agents
- Skill creation from successful workflows using `SKILL.md`
- Recovery loops that retry with context on unhandled failures
- Scheduler for unattended recurring automations
- Parallel subagent orchestration
- Model/provider agnostic operation (switch providers without rewrites)

## Embedding Hermes in other agents

Use Daedalus as the single Hermes source of truth.
Client repos should integrate through `integrations/hermes_client.py` and the contract in `integrations/EMBEDDING.md`.

### Public embedding surface

- `load_memory(agent_id) -> dict`
- `save_memory(agent_id, payload) -> None`
- `register_agent(agent_id, capabilities) -> None`
- `self_heal(error_context, retry_fn) -> Any`

### Minimal embedding flow

1. Register the agent and declared capabilities.
2. Load durable memory at run start.
3. Execute normal business logic.
4. Save outcomes and learnings.
5. On unhandled errors, call `self_heal(...)` to retry with context.

### MCP integration surface

For MCP-native embeddings, use `agent/transports/hermes_tools_mcp_server.py`.
Do not copy server internals into other repos.

## Installation

### Linux, macOS, WSL2

```bash
curl -fsSL https://github.com/tejaskembalkar-ship-it/Daedalus/raw/main/scripts/install.sh | bash
```

### Windows (PowerShell)

```powershell
iex (irm https://github.com/tejaskembalkar-ship-it/Daedalus/raw/main/scripts/install.ps1)
```

## Quick start

```bash
hermes
hermes model
hermes tools
hermes gateway
hermes setup
hermes doctor
```

## Contributing

```bash
git clone https://github.com/tejaskembalkar-ship-it/Daedalus.git
cd Daedalus
./setup-hermes.sh
./hermes
```

## Credits / Attribution

Daedalus is derived from [Hermes Agent](https://github.com/NousResearch/hermes-agent) by Nous Research.
Attribution and licensing are preserved; see [LICENSE](LICENSE).

## License

MIT, see [LICENSE](LICENSE).
