from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from utils.openai_handler import process_query

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

@app.post("/process")
def process(request: QueryRequest):
    if not request.query:
        raise HTTPException(status_code=400, detail="Query is required")

    result = process_query(request.query)

    return {
        "query": request.query,
        "response": result
    }