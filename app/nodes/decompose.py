from app.services.llm import call_llm


def decompose(state):
    topic = state["topic"]

    prompt = f'''
DGenerate exactly 3 short, clear sub-questions.

Rules:
- Only output questions
- One question per line
- No numbering
- No explanations
- No headings

Topic: {topic}'''
    
    response = call_llm(prompt)

    questions = [q.strip() for q in response.split("\n") if q.strip()]

    return {
        "question": questions, 
        "answer": [],
        "index": 0, 
        "retries": 0
    }
