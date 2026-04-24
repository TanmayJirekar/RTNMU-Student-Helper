import fitz  # PyMuPDF
import os

def process_pdf(file_path):
    """
    Extracts text from a given PDF file path.
    """
    try:
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error processing PDF: {e}")
        return None

def save_uploaded_file(uploaded_file, destination_dir="data"):
    """
    Saves an uploaded Streamlit file to the local directory.
    """
    os.makedirs(destination_dir, exist_ok=True)
    file_path = os.path.join(destination_dir, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path
