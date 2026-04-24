import os
import fitz # PyMuPDF
from database import get_db_connection

def generate_dummy_pdf(filename, text):
    os.makedirs("data", exist_ok=True)
    filepath = os.path.join("data", filename)
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 50), text)
    doc.save(filepath)
    doc.close()
    return filepath

def populate_dummy_data():
    conn = get_db_connection()
    c = conn.cursor()
    
    # Check if empty
    c.execute("SELECT COUNT(*) FROM pyqs")
    if c.fetchone()[0] > 0:
        print("Data already exists. Skipping.")
        conn.close()
        return

    print("Generating dummy PDFs & DB entries...")
    
    # 1. Dummy Paper 1
    text1 = "RTMNU Question Paper\nSubject: Operating Systems\n\nQ.1 What is an Operating System? Explain its types.\nQ.2 Explain paging and segmentation.\nQ.3 What is a deadlock? Explain Bankers Algorithm."
    fp1 = generate_dummy_pdf("os_2023.pdf", text1)
    
    # 2. Dummy Paper 2
    text2 = "RTMNU Question Paper\nSubject: Operating Systems\n\nQ.1 What is an Operating System? Explain its types.\nQ.2 Write short notes on virtual memory.\nQ.3 What is a deadlock? Give conditions for deadlock."
    fp2 = generate_dummy_pdf("os_2022.pdf", text2)
    
    # 3. Dummy Paper 3 (Database)
    text3 = "RTMNU Question Paper\nSubject: Database Management Systems\n\nQ.1 What is normalization? Explain 1NF and 2NF.\nQ.2 Write SQL query for inner join.\nQ.3 What are ACID properties?"
    fp3 = generate_dummy_pdf("dbms_2023.pdf", text3)
    
    c.execute("INSERT INTO pyqs (course, semester, subject, year, filename, filepath, uploaded_by) VALUES (?, ?, ?, ?, ?, ?, ?)",
              ("B.E / B.Tech (CSE)", 5, "Operating Systems", "2023", "os_2023.pdf", fp1, "admin"))
    c.execute("INSERT INTO pyqs (course, semester, subject, year, filename, filepath, uploaded_by) VALUES (?, ?, ?, ?, ?, ?, ?)",
              ("B.E / B.Tech (CSE)", 5, "Operating Systems", "2022", "os_2022.pdf", fp2, "admin"))
    c.execute("INSERT INTO pyqs (course, semester, subject, year, filename, filepath, uploaded_by) VALUES (?, ?, ?, ?, ?, ?, ?)",
              ("B.E / B.Tech (CSE)", 5, "Database Management Systems", "2023", "dbms_2023.pdf", fp3, "admin"))

    c.execute("INSERT INTO answers (question_text, subject, model_answer, marks, uploaded_by) VALUES (?, ?, ?, ?, ?)",
              ("What is an Operating System? Explain its types.", "Operating Systems", "An OS is a system software that manages computer hardware... Types: Batch, Time-sharing, Distributed, RTOS.", 10, "admin"))

    conn.commit()
    conn.close()
    print("Done!")

if __name__ == "__main__":
    populate_dummy_data()
