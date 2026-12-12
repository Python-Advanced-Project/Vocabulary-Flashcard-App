"""
JSON_SCHEMA = {
    "explanation": "Simple explanation of the provided word",
    "examples": {
        "sentence_1": "Example sentence of the provided word",
        "sentence_2": "Example sentence of the provided word",
    },
    "questions": {
        "question_1": "Quiz question based in vocabulary building on the provided word",
        "question_2": "Quiz question based in vocabulary building on the provided word",
        "question_3": "Quiz question based in vocabulary building on the provided word",
    },
    "tricks": "Memory tricks based in vocabulary building for the provided word",
}

PROMPT = f"The provided word is {SEARCH_WORD}. Follow JSON schema.<JSONSchema>{json.dumps(JSON_SCHEMA)}</JSONSchema>"
"""

from pydantic import BaseModel, Field


class ExampleSentence(BaseModel):
    sentence: str = Field(description="Using the provided word in an example sentence.")


class QuizQuestion(BaseModel):
    question: str = Field(
        description="Quiz question based in vocabulary building on the provided word."
    )
    options: list[str] = Field(
        description="4 options for the quiz question. One is correct and the others are wrong."
    )
    answer: int = Field(description="The index of the correct option")


class GeminiOutput(BaseModel):
    explanation: str = Field(description="Simple explanation of the provided word.")
    examples: list[ExampleSentence] = Field(
        description="List of example sentences containing the provided word."
    )
    questions: list[QuizQuestion] = Field(
        description="List of vocabulary building quiz questions, options and answer for the provided word."
    )
    tricks: str = Field(
        description="Memory tricks based in vocabulary building for the provided word."
    )
