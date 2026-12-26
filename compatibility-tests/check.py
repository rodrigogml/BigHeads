"""Troca duas pausas entre os executores no mesmo catálogo, sem chamar um modelo."""

import json
import subprocess
from pathlib import Path

from bigheads import BackendResult, BigHeadsExecutor, ExecutionContinuation, ExecutionRequest, ExecutorConfig


ROOT = Path(__file__).resolve().parents[1]


class LocalTransport:
    def __init__(self, raw):
        self.raw = raw

    def run(self, call, config, *, on_event, cancel_event):
        return BackendResult(raw_response=self.raw, session_id="original")


def check():
    data = json.loads((ROOT / "compatibility-tests/discovery.json").read_text(encoding="utf-8"))
    raw = next(c["raw_response"] for c in data["cases"] if c["expected"] == "needs_creator")
    executor = BigHeadsExecutor(
        ExecutorConfig(catalog_paths=(ROOT / "catalog",)),
        backend=LocalTransport(raw),
    )
    request = ExecutionRequest(
        specialist_id=data["specialist_id"], work_id=data["work_id"], inputs=data["inputs"],
        working_directory=ROOT, allowed_block_types=("text",), developer_instructions=("Responda em português.",),
    )
    first = executor.execute(request)
    process = subprocess.run(
        ["php", str(ROOT / "compatibility-tests/resume.php")],
        input=json.dumps(first.continuation.to_dict(), ensure_ascii=False).encode("utf-8"),
        stdout=subprocess.PIPE, timeout=30, check=True, cwd=ROOT,
    )
    state = ExecutionContinuation.from_dict(json.loads(process.stdout))
    next_call = executor.prepare_resume(state, reconstruct=True)
    if (state.status != "continue" or state.call_id == first.call_id
            or state.execution_id != first.execution_id or state.request.to_dict() != request.to_dict()
            or json.loads(next_call.prompt) != data["inputs"]
            or next_call.history[0]["message_to_creator"] != first.message_to_creator
            or next_call.history[0]["creator_response"] != "Sim, por telefone."
            or next_call.history[1]["status"] != "continue"):
        raise AssertionError("A execução perdeu dados entre as retomadas.")
    print("OK: needs_creator (Python) -> continue (PHP) -> reconstrução (Python)")


if __name__ == "__main__":
    check()
