from google import genai
from google.genai._gaos.errors import genaidefaulterror

from utils import GeminiOutput

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a JSON using the prompt and schema provided
"""


class GeminiAPI:
    def __init__(self, word, api_key, schema=GeminiOutput) -> None:
        self.word = word
        self.api_key = api_key
        self.schema = schema
        self.prompt = """
    SENTENCES: Return exactly two example sentences.
    QUIZ QUESTIONS: Return exactly three quiz questions. Ensure you randomize the correct option's index for each question.
    OPTIONS: Return exactly three options per question, using simpler vocabulary or equivalent vocabulary words.
    IMPORTANT: Return only the raw JSON, no backticks, no markdown formatting, no additional text.
    """

        """
        TODO: Add a function that calls the Gemini API
        using the provided prompt and schema and returns
        JSON response
        """

    def get_response(self):
        prompt = f"The provided word is {self.word}.\n{self.prompt}"
        client = genai.Client(api_key=self.api_key)

        try:
            interaction = client.interactions.create(
                model="gemini-3.1-flash-lite",
                input=prompt,
                response_format={
                    "type": "text",
                    "mime_type": "application/json",
                    "schema_": self.schema.model_json_schema(),
                },
            )
        except genaidefaulterror as error:
            return error
        else:
            return interaction.output_text
