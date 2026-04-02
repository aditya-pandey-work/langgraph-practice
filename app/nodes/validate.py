
def validator(state):
    answer = state["current_ans"]

    if len(answer.split()) < 50:
        return {"is_valid": False}
    else:
        return {"is_valid": True}