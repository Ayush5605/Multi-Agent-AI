import json

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from pipeline import run_research_pipeline

app = FastAPI()


class Request(BaseModel):
    topic: str = Field(min_length=1, max_length=500)


@app.post("/api/research")
def research(req: Request):
    def events():
        try:
            for key, value in run_research_pipeline(req.topic):
                yield json.dumps({"key": key, "value": value}) + "\n"
        except Exception as e:
            yield json.dumps({"error": str(e)}) + "\n"

    return StreamingResponse(events(), media_type="application/x-ndjson")
