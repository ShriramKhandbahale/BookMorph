from typing import TypedDict, List, Dict

class GraphState(TypedDict):
    agent_name: str
    user_input: str
    agent_config: Dict
    context: str
    history: List[str]
    prompt: str
    response: str