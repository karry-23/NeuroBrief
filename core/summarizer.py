import os
import textwrap
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"

from transformers import pipeline

class Summarizer:
    def __init__(self):
        # We use a dictionary to lazy-load models to save memory and avoid reloading
        self.models = {}
        # Define a safe word limit for chunks (400 words is safely under the 512/1024 token limit)
        self.chunk_word_limit = 400

    def _load_model(self, language: str):
        """
        Lazy loads the HuggingFace summarization model based on the chosen language.
        """
        if language == "English" and "English" not in self.models:
            print("Loading English model (facebook/bart-large-cnn)...")
            pipe = pipeline("summarization", model="facebook/bart-large-cnn")
            # Explicitly force max_length to prevent index out of range bypassing truncation
            pipe.tokenizer.model_max_length = 1024
            self.models["English"] = pipe
            
        elif language == "Hindi" and "Hindi" not in self.models:
            print("Loading Multilingual model (csebuetnlp/mT5_multilingual_XLSum)...")
            pipe = pipeline("summarization", model="csebuetnlp/mT5_multilingual_XLSum")
            pipe.tokenizer.model_max_length = 1024
            self.models["Hindi"] = pipe

        return self.models.get(language)

    def _chunk_text(self, text: str) -> list:
        """
        Splits a long document into smaller, manageable chunks based on character count.
        Using character chunks (e.g., 1500 chars) is much safer than words because it
        prevents crashes on extremely long strings without spaces.
        """
        # A typical token is ~4 chars. 1024 tokens is ~4096 chars.
        # Using 1500 chars ensures we stay safely below the limit under all circumstances.
        return textwrap.wrap(text, width=1500, break_long_words=True)

    def summarize(self, text: str, language: str = "English", length_profile: str = "Medium") -> str:
        """
        Generates an abstractive summary of the text using a chunking mechanism.
        length_profile can be 'Short', 'Medium', or 'Detailed'.
        """
        if not text or len(text.strip()) == 0:
            return "Please provide some text to summarize."

        input_words = len(text.split())
        
        if input_words < 50:
            return "Text is too short to summarize. Please provide at least 50 words."

        # Ensure the model is loaded
        model_pipeline = self._load_model(language)
        
        if not model_pipeline:
            return "Error loading model for the selected language."

        # Split text into safe chunks
        chunks = self._chunk_text(text)
        chunk_summaries = []
        
        try:
            for chunk in chunks:
                chunk_words = len(chunk.split())
                
                # Prevent crashing on extremely small or empty chunks
                if chunk_words < 20:
                    chunk_summaries.append(chunk)
                    continue

                # Define length constraints dynamically based on the chunk's length and profile
                if length_profile == "Short":
                    max_len = max(30, int(chunk_words * 0.2))
                    min_len = max(10, int(chunk_words * 0.05))
                elif length_profile == "Detailed":
                    max_len = max(80, int(chunk_words * 0.6))
                    min_len = max(30, int(chunk_words * 0.3))
                else: # Medium
                    max_len = max(50, int(chunk_words * 0.4))
                    min_len = max(15, int(chunk_words * 0.15))

                # Upper bounds to ensure safe tokenization for individual chunks
                max_len = min(max_len, 250)
                min_len = min(min_len, max_len - 10)

                # Process the chunk with truncation=True and num_beams for output quality
                output = model_pipeline(
                    chunk, 
                    max_length=max_len, 
                    min_length=min_len, 
                    do_sample=False, 
                    num_beams=4, 
                    truncation=True
                )
                
                chunk_summaries.append(output[0]['summary_text'])

            # Combine all individual chunk summaries into the final output
            final_summary = " ".join(chunk_summaries)
            return final_summary

        except Exception as e:
            # Proper error handling instead of raw traceback crashes
            return f"An error occurred during summarization: {str(e)}"