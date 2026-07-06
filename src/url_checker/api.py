from fastapi import FastAPI
from pydantic import BaseModel, Field

from .checker import URLChecker

app = FastAPI(title="URL Trust Checker", version="0.1.0")
checker = URLChecker()


class CheckRequest(BaseModel):
    url: str = Field(..., examples=["https://github.com"])


class CheckResponse(BaseModel):
    url: str
    fqdn: str
    verdict: str
    score: float
    reasons: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/check", response_model=CheckResponse)
def check_url(request: CheckRequest) -> dict:
    return checker.check(request.url)


def run(host: str = "127.0.0.1", port: int = 8000) -> None:
    import uvicorn

    uvicorn.run("url_checker.api:app", host=host, port=port, reload=False)
