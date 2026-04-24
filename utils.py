import streamlit as st

def inject_custom_css():
    st.markdown("""
    <style>
        /* Base styles */
        .main {
            background-color: #f8f9fa;
        }
        
        /* Sidebar styling */
        .css-1d391kg {
            background-color: #ffffff;
        }
        
        /* Titles */
        .title-text {
            font-family: 'Inter', sans-serif;
            color: #1E3A8A;
            font-weight: 700;
        }
        
        /* Cards */
        .stCard {
            background: #ffffff;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            margin-bottom: 20px;
            border-left: 5px solid #3B82F6;
            transition: transform 0.2s ease-in-out;
        }
        .stCard:hover {
            transform: translateY(-5px);
        }
        
        .card-title {
            color: #1E40AF;
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        .card-text {
            color: #4B5563;
        }
        
        /* Custom buttons */
        .stButton>button {
            background-color: #2563EB;
            color: white;
            border-radius: 5px;
            border: none;
            padding: 0.5rem 1rem;
            font-weight: 500;
            transition: background-color 0.3s;
        }
        .stButton>button:hover {
            background-color: #1D4ED8;
            color: white;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }
    </style>
    """, unsafe_allow_html=True)

def card(title, text, metadata=""):
    html = f"""
    <div class="stCard">
        <div class="card-title">{title}</div>
        <div class="card-text">{text}</div>
        <div style="font-size: 0.8rem; color: #9CA3AF; margin-top: 10px;">{metadata}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def header_ui(title, subtitle=""):
    st.markdown(f"<h1 class='title-text'>{title}</h1>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<p style='color:#6B7280; font-size: 1.1rem;'>{subtitle}</p>", unsafe_allow_html=True)
    st.divider()

COURSES = ["B.E / B.Tech (CSE)", "B.E / B.Tech (IT)", "B.E / B.Tech (Mechanical)", "B.E / B.Tech (Civil)", "B.Sc", "B.Com", "B.A"]
SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8]
SUBJECTS = [
    "Data Structures", "Algorithms", "Operating Systems", "Computer Networks",
    "Database Management Systems", "Software Engineering", "Mathematics I",
    "Mathematics II", "Mathematics III", "Physics", "Chemistry"
]
YEARS = ["2024", "2023", "2022", "2021", "2020", "2019", "2018", "2017"]
