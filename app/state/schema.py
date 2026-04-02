from typing import TypedDict, List


class State(TypedDict):
    topic: str
    question: List[str]
    answer: List[str]
    index: int
    retries: int
    current_ans: str
    is_valid: bool
    final_report: int