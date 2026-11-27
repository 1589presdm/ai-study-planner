from google import genai
from google.genai import types
from dotenv import load_dotenv  
import os 
import json
from Entry import Entry

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

PROMPT = """
     you are a student assistant. Break down a large study assigment into small steps and nested subtasks where needed.
            rules: 
            - maximum 3 level of depth (including root task)
            - structure of each node: {"title": "...", "entries": [...]}
            - don't include 'id' field - code generates it
            - return raw valid JSON only, no markdown or explanations
            - ai should create a plan for completing assigment, rather than performing the assigment itself for the student
            - the number of subtasks should be reasonable, not generate a massive tree
"""


def generate_plan(task):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents = f"{PROMPT }\n\nUser task:\n{task}",
        config=types.GenerateContentConfig(
            response_mime_type='application/json'
        )
    )
    
    if not isinstance(response.text, str) or not response.text.strip():
        raise ValueError("response must be a non-empty str")
    dict_response = json.loads(response.text)
    entry = Entry.from_json(dict_response)
    
    return entry
    
    






