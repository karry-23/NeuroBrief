import fitz  # PyMuPDF
import io

def parse_pdf(file_bytes: bytes) -> str:
    """
    Parses a PDF file from bytes and extracts all text.
    """
    try:
        # Open the PDF from bytes
        pdf_document = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            text += page.get_text()
        return text.strip()
    except Exception as e:
        return f"Error parsing PDF: {str(e)}"

def parse_txt(file_bytes: bytes) -> str:
    """
    Parses a text file from bytes.
    """
    try:
        return file_bytes.decode("utf-8").strip()
    except Exception as e:
        return f"Error parsing TXT: {str(e)}"

def extract_text(uploaded_file) -> str:
    """
    Takes a Streamlit UploadedFile object and extracts text based on its extension.
    """
    file_bytes = uploaded_file.read()
    filename = uploaded_file.name.lower()
    
    if filename.endswith(".pdf"):
        return parse_pdf(file_bytes)
    elif filename.endswith(".txt"):
        return parse_txt(file_bytes)
    else:
        return "Unsupported file format. Please upload a .txt or .pdf file."
