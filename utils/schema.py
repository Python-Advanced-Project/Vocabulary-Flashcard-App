"""
JSON_SCHEMA = {
    "explanation": "Simple explanation of the provided word",
    "examples": {
        "sentence": "Example sentence of the provided word",
        "sentence": "Example sentence of the provided word",
    },
    "questions": {
        "question": "Quiz question based in vocabulary building on the provided word",
        "question": "Quiz question based in vocabulary building on the provided word",
        "question": "Quiz question based in vocabulary building on the provided word",
    },
    "tricks": "Memory tricks based in vocabulary building for the provided word",
}

"""

from pydantic import BaseModel, Field


class QuizQuestion(BaseModel):
    question: str = Field(
        description="Quiz question based on vocabulary building for the provided word."
    )
    options: list[str] = Field(description="Answer choices for the question.")
    answer: int = Field(
        description="Zero-based index of the correct option in options."
    )


class GeminiOutput(BaseModel):
    explanation: str = Field(description="Simple explanation of the provided word.")
    examples: list[str] = Field(
        description="Example sentences using the provided word."
    )
    questions: list[QuizQuestion] = Field(
        description="Quiz questions with options and answers."
    )
    tricks: str = Field(description="Memory tricks for the provided word.")
