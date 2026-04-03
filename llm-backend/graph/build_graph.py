from langgraph.graph import StateGraph
from graph.state import GraphState

from graph.nodes.agent_node import agent_node
from graph.nodes.rag_node import rag_node
from graph.nodes.prompt_node import prompt_node
from graph.nodes.llm_node import llm_node
from graph.nodes.memory_node import read_memory_node, write_memory_node

def build_graph():
    builder = StateGraph(GraphState)

    builder.add_node("agent", agent_node)
    builder.add_node("rag", rag_node)
    builder.add_node("prompt", prompt_node)
    builder.add_node("llm", llm_node)
    builder.add_node("read_memory", read_memory_node)
    builder.add_node("write_memory", write_memory_node)

    builder.set_entry_point("agent")

    builder.add_edge("agent", "read_memory")
    builder.add_edge("read_memory", "rag")
    builder.add_edge("rag", "prompt")
    builder.add_edge("prompt", "llm")
    builder.add_edge("llm", "write_memory")

    return builder.compile()