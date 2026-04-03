from memory.global_memory import memory

def read_memory_node(state):
    history = [
        f"{h['speaker']}: {h['text']}"
        for h in memory.get_recent()
    ]
    return {**state, "history": history}

def write_memory_node(state):
    memory.add("user", state["user_input"])
    memory.add(state["agent_name"], state["response"])
    return state