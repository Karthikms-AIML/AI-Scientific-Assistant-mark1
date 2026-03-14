from fastapi import FastAPI
from pydantic import BaseModel
from orchestrator.agent_graph import graph

app = FastAPI(title="Agentic AI Scientific Assistant")


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def root():
    return {"message": "Agentic AI system is running"}


@app.post("/ask")
def ask_question(request: QueryRequest):

    result = graph.invoke({"query": request.query})

    return {
        "query": request.query,
        "cra_result": result.get("cra_result"),
        "ddra_result": result.get("ddra_result"),
        "dpea_result": result.get("dpea_result"),
        "reasoning": result
    }