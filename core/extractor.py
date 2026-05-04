from keybert import KeyBERT

class Extractor:
    def __init__(self):
        # We lazy-load the KeyBERT model to save resources on startup
        self.kw_model = None

    def _load_model(self):
        if self.kw_model is None:
            print("Loading KeyBERT model...")
            self.kw_model = KeyBERT()

    def extract_keywords(self, text: str, top_n: int = 5) -> list:
        """
        Extracts the top N keywords from the provided text using KeyBERT.
        """
        if not text or len(text.strip()) == 0:
            return []
            
        self._load_model()
        
        # Extract keywords. KeyBERT returns a list of tuples: (keyword, score)
        keywords_with_scores = self.kw_model.extract_keywords(
            text, 
            keyphrase_ngram_range=(1, 2), 
            stop_words='english', 
            top_n=top_n
        )
        
        # Just return the keyword strings, ignoring the scores for simplicity
        return [kw[0] for kw in keywords_with_scores]

    def extract_key_points(self, text: str, num_points: int = 3) -> list:
        """
        A naive approach to extract key points by picking sentences that contain the most keywords.
        In a more advanced setup, this could use extractive summarization logic just for the bullets.
        """
        keywords = self.extract_keywords(text, top_n=10)
        sentences = text.replace('!', '.').replace('?', '.').split('.')
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        
        if not sentences:
            return []
            
        # Score sentences based on keyword overlap
        sentence_scores = []
        for sent in sentences:
            score = sum(1 for kw in keywords if kw.lower() in sent.lower())
            sentence_scores.append((score, sent))
            
        # Sort by score and take the top N sentences
        sentence_scores.sort(key=lambda x: x[0], reverse=True)
        top_sentences = [sent for score, sent in sentence_scores[:num_points]]
        
        return top_sentences
