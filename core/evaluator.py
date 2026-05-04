from rouge_score import rouge_scorer

class Evaluator:
    def __init__(self):
        # Initialize the ROUGE scorer for ROUGE-1, ROUGE-2, and ROUGE-L
        self.scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)

    def evaluate(self, reference_summary: str, generated_summary: str) -> dict:
        """
        Calculates the ROUGE scores comparing a generated summary against a reference summary.
        
        Returns:
            dict: Contains precision, recall, and f1 scores for each ROUGE metric.
        """
        if not reference_summary or not generated_summary:
            return {"error": "Both reference and generated summaries are required for evaluation."}

        scores = self.scorer.score(reference_summary, generated_summary)
        
        # Format the output into a more readable dictionary
        formatted_scores = {}
        for metric, score in scores.items():
            formatted_scores[metric] = {
                "precision": round(score.precision, 4),
                "recall": round(score.recall, 4),
                "f1_score": round(score.fmeasure, 4)
            }
            
        return formatted_scores
