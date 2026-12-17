from pydantic import BaseModel, Field


class QuizQuestion(BaseModel):
    """One multiple-choice question returned by Gemini."""

    # Field descriptions become part of the JSON schema sent to Gemini, which
    # helps the model understand what each field should contain.
    question: str = Field(
        description="Quiz question based on vocabulary building for the provided word."
    )
    options: list[str] = Field(description="Answer choices for the question.")
    # Zero-based index matches the radio button value in QuizGUI.
    answer: int = Field(
        description="Zero-based index of the correct option in options."
    )


class GeminiOutput(BaseModel):
    """The full JSON shape requested from Gemini for one word."""

    explanation: str = Field(description="Simple explanation of the provided word.")
    examples: list[str] = Field(
        description="Example sentences using the provided word."
    )
    # A list of nested QuizQuestion objects; Pydantic includes this nesting in
    # the generated schema automatically.
    questions: list[QuizQuestion] = Field(
        description="Quiz questions with options and answers."
    )
    tricks: str = Field(description="Memory tricks for the provided word.")
