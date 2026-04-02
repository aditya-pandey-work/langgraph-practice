from app.services.llm import call_llm

def agent(state):
    index = state["index"]
    question = state["question"][index]

    if index == 0: 
        prompt = f"Answer analytically... Question: {question}"
    elif index == 1:
        prompt = f"Answer economically... Question: {question}"
    else:
        prompt = f"Answer with solution... Question: {question}"

    ans = call_llm(prompt)

    return {**state, 
        "current_ans": ans
    }