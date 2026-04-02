from app.services.llm import call_llm

def join(state):    
    topic = state["topic"]
    answer = state["answer"]

    prompt = f"""Create a structured report on {topic}
    inculdint only points menioned in reference.
    Reference: {answer}
    combine all answers together and make in under 150 words
    DON'T INCLUDE ANYTHING ELSE
    """

    res = call_llm(prompt)

    # for chunk in call_llm(prompt):
    #     yield {"final_report": chunk}

    return {
        "final_report": res
    }