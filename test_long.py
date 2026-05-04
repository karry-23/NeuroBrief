from core.summarizer import Summarizer
import traceback

def test_long():
    summarizer = Summarizer()
    
    # Create a dummy text of 5000 words (approx 30,000 characters)
    text = "artificial intelligence " * 5000
    
    try:
        summary = summarizer.summarize(text, language="English", length_profile="Medium")
        print("Summary generated successfully.")
        print(f"Summary length: {len(summary)}")
        print(summary[:500])
    except Exception as e:
        print(f"Error: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    test_long()
