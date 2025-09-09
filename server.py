import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

from classify import classify_log  # Assuming your function is named classify_log

app = FastAPI()


class LogRequest(BaseModel):
    log_message: str
    source: str


class LogResponse(BaseModel):
    classification: str


@app.post("/", response_model=LogResponse)
async def classify_log_endpoint(request: LogRequest):
    classification = classify_log(request.source, request.log_message)
    return LogResponse(classification=classification)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
