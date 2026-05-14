from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-3.1-flash-lite")
while True:
    text_input = input("Write a message: ")
    if not text_input.strip():
        print("Please write a message...")
        print("-----------------------------------------------")
        continue
    elif text_input.lower() == "quit":
        break
    
    try:
        response = model.generate_content(text_input)
    except ConnectionError:
        print("No internet")
        print("-----------------------------------------------")
    except Exception as e:
        print(f"Error: {e}")
        print("-----------------------------------------------")
    else:
        print(f"Chatbot: {response.text}")
        print("-----------------------------------------------")
