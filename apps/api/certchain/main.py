from fastapi import FastAPI

app = FastAPI(title="CertChain API")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}
