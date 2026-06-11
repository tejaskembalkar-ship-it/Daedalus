from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable


def _default_runtime_dir() -> Path:
    custom = os.environ.get("HERMES_RUNTIME_DIR")
    if custom:
        return Path(custom).expanduser()
    return Path.home() / ".hermes"


@dataclass
class HermesClient:
    """
    Thin embedding facade for non-Daedalus repos.

    This facade intentionally keeps a tiny public surface so other agents
    can integrate with Hermes without depending on Daedalus internals.
    """

    runtime_dir: Path | None = None

    def __post_init__(self) -> None:
        self._runtime_dir = (self.runtime_dir or _default_runtime_dir()).expanduser()
        self._embed_dir = self._runtime_dir / "embedded"
        self._memory_dir = self._embed_dir / "memory"
        self._registry_path = self._embed_dir / "registry.json"
        self._memory_dir.mkdir(parents=True, exist_ok=True)

    def _memory_path(self, agent_id: str) -> Path:
        safe_agent_id = agent_id.replace("/", "_").replace("\\", "_")
        return self._memory_dir / f"{safe_agent_id}.json"

    def _load_registry(self) -> Dict[str, Any]:
        if not self._registry_path.exists():
            return {"agents": {}}
        try:
            return json.loads(self._registry_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return {"agents": {}}

    def _save_registry(self, data: Dict[str, Any]) -> None:
        self._registry_path.parent.mkdir(parents=True, exist_ok=True)
        self._registry_path.write_text(
            json.dumps(data, indent=2, sort_keys=True),
            encoding="utf-8",
        )

    def load_memory(self, agent_id: str) -> Dict[str, Any]:
        path = self._memory_path(agent_id)
        if not path.exists():
            return {}
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return {}

    def save_memory(self, agent_id: str, payload: Dict[str, Any]) -> None:
        path = self._memory_path(agent_id)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

    def register_agent(self, agent_id: str, capabilities: Iterable[str]) -> None:
        registry = self._load_registry()
        registry.setdefault("agents", {})
        registry["agents"][agent_id] = {"capabilities": sorted(set(capabilities))}
        self._save_registry(registry)

    def self_heal(
        self,
        error_context: Dict[str, Any],
        retry_fn: Callable[[], Any],
    ) -> Any:
        """
        Minimal recovery primitive for embedded adapters.

        Strategy:
        1) execute one retry immediately with the same context
        2) if retry fails, raise the second exception
        """
        _ = error_context
        return retry_fn()
