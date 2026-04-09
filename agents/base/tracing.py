from __future__ import annotations

import time
import uuid
from contextlib import contextmanager
from typing import Any, Dict, Generator


def generate_trace_id() -> str:
    return str(uuid.uuid4())


@contextmanager
def trace_span(agent_name: str, context_summary: Dict[str, Any]) -> Generator[Dict[str, Any], None, None]:
    start = time.time()
    trace = {
        "agent_name": agent_name,
        "started_at": start,
        "context_summary": context_summary,
        "warnings": [],
        "errors": [],
    }
    try:
        yield trace
    except Exception as exc:
        trace["errors"].append(str(exc))
        raise
    finally:
        trace["finished_at"] = time.time()
        trace["duration_ms"] = round((trace["finished_at"] - start) * 1000, 2)