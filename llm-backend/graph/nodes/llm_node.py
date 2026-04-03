from langchain_core.messages import BaseMessage
from llm.llm import llm

def llm_node(state):
    response = llm.invoke(state["prompt"])
    text = response.content if isinstance(response, BaseMessage) else response
    return {**state, "response": text}