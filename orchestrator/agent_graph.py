from langgraph.graph import StateGraph
from typing import TypedDict

from agents.cra_agent import CRAAgent
from agents.ddra_agent import DDRAAgent
from agents.dpea_agent import DPEAAgent


class AgentState(TypedDict):
    query: str
    cra_result: str
    ddra_result: str
    dpea_result: str

cra = CRAAgent()
ddra = DDRAAgent()
dpea = DPEAAgent()


def run_cra(state):

    result = cra.run(state["query"])

    return {"cra_result": result}


def run_ddra(state):

    result = ddra.run(state["query"])

    return {"ddra_result": result}


def run_dpea(state):

    result = dpea.run(state["query"])

    return {"dpea_result": result}


builder = StateGraph(AgentState)

builder.add_node("CRA", run_cra)
builder.add_node("DDRA", run_ddra)
builder.add_node("DPEA", run_dpea)

builder.set_entry_point("CRA")

builder.add_edge("CRA", "DDRA")
builder.add_edge("DDRA", "DPEA")

graph = builder.compile()