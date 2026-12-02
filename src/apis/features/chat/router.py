import json
from collections.abc import AsyncIterator
from functools import lru_cache
from typing import Any

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from src.apis.features.chat.schemas import ChatRequest, ResetRequest
from src.apis.features.chat.sessions import store
from src.constants import DEMO_QUESTIONS
from src.logging import get_logger
from src.observability.tracing import new_request_id, run_config

logger = get_logger("Chat")

router = APIRouter(prefix="/api", tags=["chat"])


@lru_cache
def get_graph():
    # Imported lazily so the app (and /health) still starts while graph nodes are TODO.
    from src.orchestrator.graph import build_graph

    return build_graph()


def _sse(payload: dict[str, Any]) -> str:
    return f"data: {json.dumps(payload, ensure_ascii=False, default=str)}\n\n"


@router.get("/demo-questions")
async def demo_questions() -> list[str]:
    return DEMO_QUESTIONS


@router.post("/chat/reset")
async def reset(payload: ResetRequest) -> dict[str, str]:
    store.reset(payload.session_id)
    return {"status": "reset"}


@router.post("/chat")
async def chat(payload: ChatRequest) -> StreamingResponse:
    return StreamingResponse(
        stream_turn(payload.session_id, payload.message.strip()),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


async def stream_turn(session_id: str, message: str) -> AsyncIterator[str]:
    """SSE frames: one `step` per finished graph node, then `answer`, then `done`.

    Only node names and the final verified answer go to the browser; internal
    state (retrieved chunks, raw tool output) stays on the server."""
    session = store.get(session_id)
    request_id = new_request_id()
    async with session.lock:
        logger.info("BEGIN request=%s", request_id)
        yield _sse({"kind": "start", "request_id": request_id})
        try:
            state = {"request_id": request_id, "unit_id": session.unit_id, "message": message}
            config = run_config(request_id=request_id, session_id=session_id)
            answer = None
            async for update in get_graph().astream(state, config, stream_mode="updates"):
                for node, values in update.items():
                    yield _sse({"kind": "step", "node": node})
                    if values and "answer" in values:
                        answer = values["answer"]
            if answer is not None:
                session.turns += [{"role": "user", "text": message}, {"role": "assistant", "text": answer.text}]
                yield _sse({"kind": "answer", "answer": answer.model_dump(mode="json")})
        except NotImplementedError as exc:
            logger.warning("request=%s hit a TODO: %s", request_id, exc)
            yield _sse({"kind": "error", "error": f"Not implemented yet: {exc}"})
        except Exception as exc:  # surface provider/tool errors to the UI instead of a dead stream
            logger.exception("request=%s failed", request_id)
            yield _sse({"kind": "error", "error": str(exc)})
        yield _sse({"kind": "done", "request_id": request_id})
        logger.info("END request=%s", request_id)
