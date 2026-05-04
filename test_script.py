import os
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"

from core.summarizer import Summarizer
from core.extractor import Extractor
from core.evaluator import Evaluator

def run_test():
    print("=== NeuroBrief Core Logic Test ===")
    
    text = (
        "Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to the natural "
        "intelligence displayed by animals including humans. AI research has been defined as the field of study "
        "of intelligent agents, which refers to any system that perceives its environment and takes actions that "
        "maximize its chance of achieving its goals. The term 'artificial intelligence' had previously been used "
        "to describe machines that mimic and display human cognitive skills that are associated with the human "
        "mind, such as learning and problem-solving. This definition has since been rejected by major AI researchers "
        "who now describe AI in terms of rationality and acting rationally."
    )
    
    print("\n1. Testing Extractor...")
    extractor = Extractor()
    try:
        keywords = extractor.extract_keywords(text, top_n=3)
        print(f"Keywords: {keywords}")
    except Exception as e:
        print(f"Extractor Error: {e}")

    print("\n2. Testing Summarizer (English, Short)...")
    summarizer = Summarizer()
    try:
        summary = summarizer.summarize(text, language="English", length_profile="Short")
        print(f"Summary: {summary}")
        
        print("\n3. Testing Evaluator...")
        evaluator = Evaluator()
        reference = "AI is the study of intelligent agents that perceive their environment and act to achieve goals."
        scores = evaluator.evaluate(reference, summary)
        print(f"ROUGE Scores: {scores}")
        
    except Exception as e:
        print(f"Summarizer/Evaluator Error: {e}")

if __name__ == "__main__":
    run_test()
