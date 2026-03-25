import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

def main():
    if not api_key:
        print("Error: GROQ_API_KEY not found in .env file.")
        return

    # Initialize the Groq client
    client = Groq(api_key=api_key)
    
    # Accept user input 
    prompt = input("Enter your prompt for Groq: ")

    try:
        # Send request to API 
        # Note: Using 'llama-3.1-8b-instant' as it is the current stable 8b model
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1024,
        )
        
        # Display response 
        print("\nGroq Response:")
        print(completion.choices[0].message.content)

    except Exception as e:
        # Handle errors gracefully as per assignment requirements
        print(f"An error occurred with Groq: {e}")

if __name__ == "__main__":
    main()