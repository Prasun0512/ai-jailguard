from fastapi import FastAPI

from jailguard.detector import JailGuardDetector
from jailguard.models import GuardRequest, GuardResult

app = FastAPI(
    title="AI JailGuard",
    description="LLM jailbreak and prompt-injection guardrail service.",
    version="0.1.0",
)

detector = JailGuardDetector()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/guard", response_model=GuardResult)
def guard(request: GuardRequest) -> GuardResult:
    return detector.scan(request.text)

