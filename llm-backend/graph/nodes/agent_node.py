from agents.loader import load_agent

def agent_node(state):
    agent_config = load_agent(state["agent_name"])
    return {**state, "agent_config": agent_config}