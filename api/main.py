import os

import httpx
from fastapi import FastAPI, Response

app = FastAPI(title="Assistant de premiers secours")

SERVICES = {
    "ollama": os.getenv("OLLAMA_URL", "http://ollama:11434") + "/api/tags",
    "qdrant": os.getenv("QDRANT_URL", "http://qdrant:6333") + "/healthz",
}


@app.get("/health")
async def health(response: Response):
    etats = {}
    async with httpx.AsyncClient(timeout=3) as client:
        for nom, url in SERVICES.items():
            try:
                (await client.get(url)).raise_for_status()
                etats[nom] = "ok"
            except httpx.HTTPError:
                etats[nom] = "indisponible"
    ok = all(e == "ok" for e in etats.values())
    if not ok:
        response.status_code = 503
    return {"statut": "ok" if ok else "degrade", "services": etats}
