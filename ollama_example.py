import requests
import json
import sys

def main():
    """
    Interacts with the local Ollama API.
    Note: Ensure Ollama is installed and running (ollama serve).
    """
    print("--- Ollama Local Inference ---")
    prompt = input("Enter your prompt for Ollama: ")
    
    # Standard local Ollama API endpoint
    url = "http://localhost:11434/api/generate"
    
    # Payload configuration
    # 'stream': False returns the full response at once instead of word-by-word
    data = {
        "model": "llama3", 
        "prompt": prompt,
        "stream": False
    }

    try:
        # Send POST request to the local server
        response = requests.post(url, json=data, timeout=30)
        
        # Check if the request was successful (HTTP 200)
        response.raise_for_status()
        
        response_data = response.json()
        
        print("\nOllama Response:")
        # Extract the generated text from the JSON response
        print(response_data.get("response", "No response field found in JSON."))

    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to Ollama.")
        print("Please ensure the Ollama desktop app is running or 'ollama serve' is active.")
    except requests.exceptions.Timeout:
        print("\nError: The request timed out. The model might be too large for your hardware.")
    except Exception as e:
        # Handle other potential errors (e.g., model not found)
        print(f"\nAn unexpected error occurred: {e}")
        print("Tip: Run 'ollama pull llama3' in your terminal to ensure the model is downloaded.")

if __name__ == "__main__":
    main()