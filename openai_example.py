import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

def main():
    """
    Interacts with the OpenAI API using the latest SDK.
    Ensure 'openai' and 'python-dotenv' are installed.
    """
    if not api_key:
        print("Error: OPENAI_API_KEY not found in your .env file.")
        return

    # Initialize the OpenAI client
    client = OpenAI(api_key=api_key)
    
    # Accept user input (prompt)
    prompt = input("Enter your prompt for OpenAI: ")

    try:
        # Send request to API
        # Using gpt-4o-mini as a modern, cost-effective default
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        
        # Display the response
        print("\nOpenAI Response:")
        print(response.choices[0].message.content)

    except Exception as e:
        # Handle errors gracefully (e.g., authentication, rate limits)
        print(f"An error occurred with OpenAI: {e}")

if __name__ == "__main__":
    main()