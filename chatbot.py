
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    print("API key not found. Check your .env file.")
    exit()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Function to ask Gemini
def ask_llm(prompt):

    instruction = "You are a helpful study assistant for a college student."

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=instruction + "\nQuestion: " + prompt
        )

        return response.text

    except Exception as e:
        print("Error:", e)
        return None


# Chatbot loop
print("Welcome to AI Study Assistant!")
print("Type 'quit' to exit.")

while True:

    question = input("\nYou: ").strip()

    # Check exit condition
    if question.lower() == "quit":
        print("Goodbye! Happy learning.")
        break

    # Check empty input
    if not question:
        print("Please enter a question.")
        continue

    # Get AI response
    answer = ask_llm(question)

    if answer:
        print("\nAI:", answer)
