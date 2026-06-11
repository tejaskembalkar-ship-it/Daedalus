# Embedding Hermes in other agents

Daedalus is the single source of truth for the Hermes runtime.
Other repositories should integrate through this contract instead of copying Hermes internals.

## Integration contract

Every adapter should perform four operations:

1. `load_memory(agent_id) -> dict`
2. `save_memory(agent_id, payload) -> None`
3. `register_agent(agent_id, capabilities) -> None`
4. `self_heal(error_context, retry_fn) -> Any`

These operations are provided by `integrations/hermes_client.py`.

## Recommended run loop

```python
from integrations.hermes_client import HermesClient

client = HermesClient()

client.register_agent(
    agent_id="prometheus",
    capabilities=["outbound", "qualification", "sequence-writing"],
)

memory = client.load_memory("prometheus")

try:
    result = run_agent_work(memory=memory)
    client.save_memory("prometheus", {"last_result": result})
except Exception as exc:
    result = client.self_heal(
        {"agent_id": "prometheus", "error": str(exc)},
        retry_fn=lambda: run_agent_work(memory=memory),
    )
```

## MCP option

If you run Hermes over MCP, keep Daedalus as the server and call it from client repos.
`agent/transports/hermes_tools_mcp_server.py` is the MCP integration surface and should remain centralized in Daedalus.

## Governance requirement

When embedding Hermes in governed systems (for example Argus),
compliance and verification checks must execute before any Hermes-initiated external action.
