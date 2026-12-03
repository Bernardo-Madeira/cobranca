from fastapi import FastAPI

app = FastAPI(title="Gestor de Cobranças")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}