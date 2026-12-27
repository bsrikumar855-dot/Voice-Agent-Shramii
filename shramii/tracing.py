"""Read a LangSmith trace back, so a check can prove it arrived."""

import os
import time
import warnings

from langchain_core.tracers.langchain import wait_for_all_tracers
from langsmith.run_trees import get_cached_client

from shramii import config


def read_trace(trace_id: str, attempts: int = 20) -> dict:
    """Flush, then poll until the root run is closed. Raises if it never appears."""
    client = get_cached_client()
    # read_run is deprecated but still the simple synchronous way to read a run back.
    warnings.filterwarnings("ignore", message=".*read_run.*")
    warnings.filterwarnings("ignore", message=".*(list_runs|get_run_url).*")
    wait_for_all_tracers()
    client.flush()
    last_error: Exception | None = None
    for _ in range(attempts):
        try:
            root = client.read_run(trace_id)
            if root.end_time is not None:
                runs = list(client.list_runs(project_name=os.environ.get("LANGSMITH_PROJECT", "default"),
                                             trace_id=trace_id))
                if runs:
                    return {
                        "name": root.name,
                        "status": root.status,
                        "error": config.redact(root.error)[:300] if root.error else None,
                        "runs": len(runs),
                        "root_runs": sum(1 for r in runs if r.parent_run_id is None),
                        "url": client.get_run_url(run=root),
                    }
        except Exception as error:  # not ingested yet
            last_error = error
        time.sleep(2)
    detail = config.redact(last_error)[:300] if last_error else "run not finished"
    raise RuntimeError(f"trace {trace_id} could not be read back: {detail}")
