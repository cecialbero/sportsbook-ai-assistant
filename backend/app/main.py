from fastapi import FastAPI

app = FastAPI(title="Kickoff API")


@app.get("/health")
def health():
    return {"status": "ok"}
