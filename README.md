# Saransh AI - Modern Abstractive Text Summarization

Saransh AI (formerly CONCISO) is an advanced NLP application that performs abstractive text summarization using state-of-the-art transformer models. It goes beyond simple sentence extraction by understanding context and generating concise, human-like summaries.

## Features

* **Abstractive Summarization:** Uses HuggingFace Transformers (`facebook/bart-large-cnn` for English, `csebuetnlp/mT5_multilingual_XLSum` for Multilingual support).
* **Multilingual Support:** Supports English and Hindi.
* **Length Control:** Generate Short, Medium, or Detailed summaries.
* **Keyword Extraction:** Automatically identifies key terms and points using KeyBERT.
* **File Uploads:** Supports direct text input, `.txt`, and `.pdf` files.
* **ROUGE Evaluation:** Built-in module to compare generated summaries against references using ROUGE-1, ROUGE-2, and ROUGE-L metrics.
* **Text-to-Speech (TTS):** Automatically generates an audio playback of the summary using gTTS.
* **Interactive UI:** Built entirely in Streamlit for an easy-to-use web interface.

## Project Architecture

```text
NeuroBrief/
│
├── core/
│   ├── __init__.py
│   ├── document_parser.py  # Handles parsing of TXT and PDF files using PyMuPDF
│   ├── summarizer.py       # Wrapper around HuggingFace pipelines for abstractive models
│   ├── extractor.py        # Keyword and key point extraction using KeyBERT
│   ├── evaluator.py        # ROUGE-score calculation wrapper
│   └── tts.py              # Text-to-speech generation using gTTS
│
├── temp_audio/             # Auto-generated directory for temporary TTS mp3 files
├── app.py                  # Main Streamlit UI
├── requirements.txt        # Python dependencies
└── README.md               # Documentation
```

## Installation Steps

1. **Clone or setup the repository** locally in your workspace.
2. **Create a virtual environment** (Recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```
3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Installing `torch` and `transformers` might take a few minutes depending on your internet connection).*

## How to Run Locally

1. Open your terminal and ensure your virtual environment is activated.
2. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
3. A browser window will automatically open at `http://localhost:8501`.
4. *Note on first run:* The application will download the HuggingFace models (`BART` and `mT5`) upon the first summarization attempt. This may take a few minutes (approx. 1.5GB to 2GB download).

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
