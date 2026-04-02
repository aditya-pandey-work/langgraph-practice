

def save(state):
    curr_ans = state["current_ans"]
    ans = state["answer"]
    ans.append(curr_ans)

    return {
        "answer": ans, 
        "index": state["index"]+1,
        "retries": 0
    }

