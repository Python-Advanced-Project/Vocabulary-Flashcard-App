from google import genai
from google.genai.errors import APIError

from utils import GeminiOutput


class GeminiAPI:
    """Ask Gemini for word details in the GeminiOutput JSON shape."""

    def __init__(self, word, api_key, schema=GeminiOutput) -> None:
        self.word = word
        self.api_key = api_key
        # The default schema is the Pydantic model from utils/schema.py. It is
        # converted to a JSON schema below so Gemini knows the expected fields.
        self.schema = schema
        # Prompt rules are explicit so the response fits what ParseJSON and the
        # GUI expect: fixed counts, raw JSON only, and random answer positions.
        self.prompt = """
    SENTENCES: Return exactly two example sentences.
    QUIZ QUESTIONS: Return exactly three quiz questions. Ensure you randomize the correct option's index for each question.
    OPTIONS: Return exactly three options per question, using simpler vocabulary or equivalent vocabulary words.
    IMPORTANT: Return only the raw JSON, no backticks, no markdown formatting, no additional text.
    """

    def get_response(self):
        """Send the word to Gemini and return the raw JSON response text."""
        # Include the word at the start so the model knows what to explain.
        prompt = f"The provided word is {self.word}.\n{self.prompt}"
        client = genai.Client(api_key=self.api_key)

        try:
            interaction = client.interactions.create(
                model="gemini-3.1-flash-lite",
                input=prompt,
                response_format={
                    "type": "text",
                    # Ask for JSON and pass the schema so the model follows
                    # the same structure as utils.GeminiOutput.
                    "mime_type": "application/json",
                    "schema_": self.schema.model_json_schema(),
                },
            )
        except APIError as error:
            # Wrap the SDK error so main.py can display a readable message.
            raise RuntimeError("Gemini API request failed: " + str(error))
        else:
            # output_text is a JSON string; ParseJSON in main.py decodes it.
            return interaction.output_text
