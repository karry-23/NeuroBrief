import streamlit as st
import os

from core.document_parser import extract_text
from core.summarizer import Summarizer
from core.extractor import Extractor
from core.evaluator import Evaluator
from core.tts import AudioGenerator

# Page config
st.set_page_config(page_title="NeuroBrief", page_icon="📝", layout="wide")

# Initialize core components using Streamlit cache to prevent reloading models on every interaction
@st.cache_resource
def get_summarizer():
    return Summarizer()

@st.cache_resource
def get_extractor():
    return Extractor()

@st.cache_resource
def get_evaluator():
    return Evaluator()

# Main app UI
st.title("📝 NeuroBrief")
st.subheader("Modern Abstractive Text Summarization")

# Sidebar for controls
with st.sidebar:
    st.header("⚙️ Configuration")
    language = st.selectbox("Language", ["English", "Hindi"])
    length_profile = st.select_slider("Summary Length", options=["Short", "Medium", "Detailed"], value="Medium")
    enable_audio = st.checkbox("Enable Text-to-Speech", value=False)
    
    st.markdown("---")
    st.markdown("""
    ### About
    **NeuroBrief** uses HuggingFace Transformers (BART/mT5) for high-quality abstractive summarization.
    """)

# Input section
st.write("### 1. Input Source Text")
input_method = st.radio("Choose input method:", ["Paste Text", "Upload File (TXT/PDF)"], horizontal=True)

source_text = ""

if input_method == "Paste Text":
    source_text = st.text_area("Enter your text here:", height=200, placeholder="Paste article or document text here...")
else:
    uploaded_file = st.file_uploader("Upload a file", type=["txt", "pdf"])
    if uploaded_file is not None:
        with st.spinner("Extracting text from file..."):
            source_text = extract_text(uploaded_file)
            st.success("Text extracted successfully!")
            with st.expander("View Extracted Text"):
                st.write(source_text[:1000] + ("..." if len(source_text) > 1000 else ""))

# Action button
if st.button("Generate Summary", type="primary"):
    if not source_text or len(source_text.strip()) == 0:
        st.warning("Please provide some text to summarize.")
    else:
        # Load components
        summarizer = get_summarizer()
        extractor = get_extractor()
        
        # Create columns for output
        col1, col2 = st.columns([2, 1])
        
        with st.spinner("Generating abstractive summary... This may take a minute on the first run as models are downloaded."):
            summary = summarizer.summarize(source_text, language=language, length_profile=length_profile)
            
        with st.spinner("Extracting keywords and key points..."):
            keywords = extractor.extract_keywords(source_text, top_n=5)
            key_points = extractor.extract_key_points(source_text, num_points=3)

        # Display Summary
        with col1:
            st.write("### ✨ Generated Summary")
            st.info(summary)
            
            # Audio Generation
            if enable_audio:
                with st.spinner("Generating audio..."):
                    audio_gen = AudioGenerator()
                    audio_path = audio_gen.generate_audio(summary, language=language)
                    if audio_path:
                        st.audio(audio_path, format="audio/mp3")
                        st.session_state['audio_path'] = audio_path # Save for potential cleanup later
        
        # Display Keywords & Key Points
        with col2:
            st.write("### 🔑 Key Information")
            st.write("**Keywords:**")
            st.markdown(", ".join([f"`{kw}`" for kw in keywords]))
            
            st.write("**Key Highlights:**")
            for point in key_points:
                st.markdown(f"- {point}")

        # Store summary in session state for evaluation step
        st.session_state['generated_summary'] = summary

st.markdown("---")

# Evaluation section
st.write("### 2. Evaluation (Optional)")
st.write("Compare the generated summary against a human-written reference summary.")

reference_summary = st.text_area("Enter Reference Summary:", height=100, placeholder="Paste a ground-truth summary here to calculate ROUGE scores...")

if st.button("Calculate ROUGE Scores"):
    if 'generated_summary' not in st.session_state:
        st.warning("Please generate a summary first.")
    elif not reference_summary:
        st.warning("Please provide a reference summary.")
    else:
        evaluator = get_evaluator()
        scores = evaluator.evaluate(reference_summary, st.session_state['generated_summary'])
        
        st.write("#### Evaluation Metrics")
        # Display metrics nicely
        m_col1, m_col2, m_col3 = st.columns(3)
        m_col1.metric("ROUGE-1 F1", f"{scores['rouge1']['f1_score']:.4f}")
        m_col2.metric("ROUGE-2 F1", f"{scores['rouge2']['f1_score']:.4f}")
        m_col3.metric("ROUGE-L F1", f"{scores['rougeL']['f1_score']:.4f}")
        
        with st.expander("View Detailed Scores"):
            st.json(scores)
