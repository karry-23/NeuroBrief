# Neuro Brief - Modern Abstractive Text Summarization

Neuro Brief (formerly CONCISO) is an advanced NLP application that performs abstractive text summarization using state-of-the-art transformer models. It goes beyond simple sentence extraction by understanding context and generating concise, human-like summaries.

## Features

* **Abstractive Summarization:** Uses HuggingFace Transformers (`facebook/bart-large-cnn` for English, `csebuetnlp/mT5_multilingual_XLSum` for Multilingual support).
* **Multilingual Support:** Supports English and Hindi.
* **Length Control:** Generate Short, Medium, or Detailed summaries.
* **Keyword Extraction:** Automatically identifies key terms and points using KeyBERT.
* **File Uploads:** Supports direct text input, `.txt`, and `.pdf` files.
* **ROUGE Evaluation:** Built-in module to compare generated summaries against references using ROUGE-1, ROUGE-2, and ROUGE-L metrics.
* **Text-to-Speech (TTS):** Automatically generates an audio playback of the summary using gTTS.
* **Interactive UI:** Built entirely in Streamlit for an easy-to-use web interface.

## Sample Input & Expected Output

### Input
**Language:** English
**Summary Length:** Medium
**Source Text:**
> "Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to the natural intelligence displayed by animals including humans. AI research has been defined as the field of study of intelligent agents, which refers to any system that perceives its environment and takes actions that maximize its chance of achieving its goals. The term 'artificial intelligence' had previously been used to describe machines that mimic and display human cognitive skills that are associated with the human mind, such as learning and problem-solving."

### Expected Output
* **Summary:** Artificial intelligence (AI) is intelligence demonstrated by machines. It is the field of study of intelligent agents, which perceives its environment and takes actions to maximize its chance of achieving its goals.
* **Keywords:** `artificial intelligence`, `intelligent agents`, `cognitive skills`, `learning problem`

## Evaluation

The project includes an objective evaluation metric using the `rouge-score` library. 
1. Paste your original text and generate a summary.
2. Paste a human-written "Reference Summary" in the evaluation section.
3. Click **Calculate ROUGE Scores**.
The system computes the Precision, Recall, and F1-Score for **ROUGE-1** (unigrams), **ROUGE-2** (bigrams), and **ROUGE-L** (longest common subsequence).

## Optional Future Improvements
* Add caching to model loading dynamically to improve switching between models.
* Use `pdfplumber` for more complex PDF layouts (tables, images).
* Implement API endpoints using FastAPI for backend-only integration.
* Add user authentication to the Streamlit app.
