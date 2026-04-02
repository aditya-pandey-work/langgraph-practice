from app.state.schema import State
from langgraph.graph import StateGraph, END



from app.nodes.agents import agent
from app.nodes.decompose import decompose
from app.nodes.join import join
from app.nodes.retry import retry
from app.nodes.save import save
from app.nodes.validate import validator


def should_retry(state):
    if not state["is_valid"] and state["retries"] < 2:
        return "retry"
    elif not state["is_valid"]:
        return "force_save"
    else:
        return "save"

def next_step(state):
    if state["index"] >= 3:
        return 'exit'
    else: 
        return "continue"


def build_graph():
    builder = StateGraph(State)

    builder.add_node("agent", agent)
    builder.add_node("decompose", decompose)
    builder.add_node("join", join)
    builder.add_node("retry", retry)
    builder.add_node("save", save)
    builder.add_node("validate", validator)

    builder.set_entry_point("decompose")

    builder.add_edge("decompose", "agent")
    builder.add_edge("agent", "validate")

    builder.add_conditional_edges("validate", should_retry, {
        "retry": "retry", 
        "save": "save", 
        "force_save": "save"
    })

    builder.add_edge("retry", "agent")

    builder.add_conditional_edges("save", next_step, {
        "continue": "agent", 
        "exit": "join"
    })

    builder.add_edge("join", END)

    return builder.compile()
