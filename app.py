import streamlit as st
import os

# Initialize components
st.set_page_config(page_title="🎓 RTMNU Exam Helper", page_icon="🎓", layout="wide")

import database as db
import auth
import utils
import ai_module
import pdf_parser
import analyzer

# Ensure DB is ready
db.initialize_database()

# Load Custom CSS
utils.inject_custom_css()

# AI Client Setup
secrets = None
if os.path.exists(".streamlit/secrets.toml"):
    try:
        secrets = st.secrets
    except Exception:
        pass

client = ai_module.get_anthropic_client(secrets)

def page_home():
    utils.header_ui("Welcome to RTMNU Exam Helper 🎓", "Your ultimate AI-powered study companion!")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        utils.card("📄 PYQs", "Access and download previous year question papers.")
    with col2:
        utils.card("📝 Solutions", "Get point-wise answers structured for RTMNU exams.")
    with col3:
        utils.card("🤖 AI Assistant", "Solve your doubts instantly with our Claude-powered helper.")

    st.markdown("### How to get started?")
    st.info("Log in or register from the sidebar. If you are an Admin, you can log in with ur id password to upload papers and generate solutions.")
    
def page_pyq():
    utils.header_ui("📂 Previous Year Question Papers")
    
    # Filter
    col1, col2, col3 = st.columns(3)
    course_filter = col1.selectbox("Filter by Course", ["All"] + utils.COURSES)
    sem_filter = col2.selectbox("Filter by Semester", ["All"] + utils.SEMESTERS)
    sub_filter = col3.selectbox("Filter by Subject", ["All"] + utils.SUBJECTS)
    
    papers = db.get_pyqs_by_filter(course_filter, sem_filter, sub_filter)
    
    if not papers:
        st.warning("No question papers found for the selected filters.")
    else:
        for paper in papers:
            with st.expander(f"{paper['year']} - {paper['subject']} ({paper['course']} Sem {paper['semester']})"):
                st.write(f"**Filename:** {paper['filename']}")
                st.write(f"**Uploaded by:** {paper['uploaded_by']}")
                
                # Check if file exists locally to offer download
                if os.path.exists(paper['filepath']):
                    with open(paper['filepath'], "rb") as f:
                        st.download_button("Download PDF", f, file_name=paper['filename'], key=f"dl_{paper['id']}")
                else:
                    st.error("File not found on server.")
                    
        # Repeated Questions Analyzer
        st.subheader("🔁 Repeated Questions Analysis")
        if st.button("Analyze Visible Papers"):
            texts = []
            for paper in papers:
                if os.path.exists(paper['filepath']):
                    text = pdf_parser.process_pdf(paper['filepath'])
                    if text: texts.append(text)
            
            if texts:
                analysis = analyzer.analyze_repeated_questions(texts)
                if analysis:
                    for item in analysis:
                        st.markdown(f"**Q:** {item['question']}")
                        st.progress(item['probability'] / 100.0)
                        st.caption(f"Frequency: {item['frequency']} | Ext. Probability: {item['probability']}%")
                else:
                    st.info("Not enough data to find repeated questions.")
            else:
                st.warning("Could not read texts from the displayed papers.")

def page_solutions():
    utils.header_ui("📝 Solutions & Answers")
    
    search_q = st.text_input("Search for a question...")
    sub_filter = st.selectbox("Subject Filter", ["All"] + utils.SUBJECTS)
    
    answers = db.search_answers(search_q, sub_filter)
    
    if answers:
        for ans in answers:
            with st.expander(f"Q: {ans['question_text'][:80]}... ({ans['marks']} Marks)"):
                st.markdown(f"**Subject:** {ans['subject']}")
                st.markdown("### Model Answer")
                st.markdown(ans['model_answer'])
    else:
        st.info("No solutions found. Admins can generate or upload them.")

def page_ai_assistant():
    utils.header_ui("🤖 RTMNU AI Assistant")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    if prompt := st.chat_input("Ask any doubt or request notes..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        with st.chat_message("assistant"):
            stream = ai_module.chat_assistant(st.session_state.messages, client)
            response = st.write_stream(stream)
        st.session_state.messages.append({"role": "assistant", "content": response})

def page_study_planner():
    utils.header_ui("📊 Smart Study Planner")
    
    with st.form("planner_form"):
        exam_date = st.date_input("Exam Date")
        subjects = st.multiselect("Select Subjects", utils.SUBJECTS)
        weak_topics = st.text_area("Your Weak Topics (comma separated)")
        
        if st.form_submit_button("Generate Plan"):
            if not subjects:
                st.error("Please select at least one subject.")
            else:
                with st.spinner("Generating your personalized plan..."):
                    plan = ai_module.generate_study_plan(", ".join(subjects), exam_date, weak_topics, client)
                    st.success("Plan Generated!")
                    st.markdown(plan)

def page_admin():
    utils.header_ui("👨‍💼 Admin Panel")
    if not auth.is_admin():
        st.error("Access Denied. Admin privileges required.")
        return
        
    tab1, tab2 = st.tabs(["Upload PYQ", "Add Solution"])
    
    with tab1:
        st.subheader("Upload Previous Year Paper")
        with st.form("upload_pyq"):
            u_course = st.selectbox("Course", utils.COURSES)
            u_sem = st.selectbox("Semester", utils.SEMESTERS)
            u_sub = st.selectbox("Subject", utils.SUBJECTS)
            u_year = st.selectbox("Year", utils.YEARS)
            uploaded_file = st.file_uploader("Upload PDF File", type=['pdf'])
            
            if st.form_submit_button("Save Paper"):
                if uploaded_file:
                    filepath = pdf_parser.save_uploaded_file(uploaded_file)
                    db.add_pyq(u_course, u_sem, u_sub, u_year, uploaded_file.name, filepath, st.session_state.user)
                    st.success("Paper uploaded successfully!")
                else:
                    st.error("Please upload a file.")
                    
    with tab2:
        st.subheader("Generate & Add Solution")
        with st.form("upload_sol"):
            s_sub = st.selectbox("Solution Subject", utils.SUBJECTS)
            s_q = st.text_area("Question Text")
            s_marks = st.selectbox("Marks", [2, 5, 10, 15])
            s_ans = st.text_area("Custom Answer (Leave blank to AI Generate)")
            
            submitted = st.form_submit_button("Save Solution")
            
        if submitted:
            if not s_q:
                st.error("Enter a question.")
            else:
                answer = s_ans
                if not answer: # AI Generation
                    with st.spinner("Generating AI Model Answer..."):
                        answer = ai_module.generate_ai_answer(s_q, s_marks, client)
                
                db.add_answer(s_q, s_sub, answer, s_marks, st.session_state.user)
                st.success("Solution added successfully!")
                if not s_ans:
                    st.info("Here is the generated answer:")
                    st.markdown(answer)

# Sidebar Navigation
st.sidebar.title("Navigation")
auth.auth_widget()

if auth.is_logged_in():
    pages = {
        "Home": page_home,
        "PYQs": page_pyq,
        "Solutions": page_solutions,
        "AI Assistant": page_ai_assistant,
        "Study Planner": page_study_planner
    }
    
    if auth.is_admin():
        pages["Admin Panel"] = page_admin
        
    choice = st.sidebar.radio("Go to", list(pages.keys()))
    pages[choice]()
else:
    page_home()
