# RTMNU Exam Helper 🎓

An AI-powered student assistance platform designed for Rashtrasant Tukadoji Maharaj Nagpur University (RTMNU) students. It helps in preparing for exams by providing previous year question papers, AI-generated solutions, repeated questions analysis, and a chatbot based on the Claude API.

## Features

- **PYQs**: Upload, view, and run statistical analysis on previous year question papers for repeated questions.
- **Solutions & Answers**: Access and auto-generate structured, mark-wise model answers.
- **AI Assistant**: A Claude-powered chatbot integrated for on-demand RTMNU questions.
- **Study Planner**: Generate personalized revision strategies based on weak topics and exam dates.
- **Admin Panel**: Secure access for managing papers and generating solutions.

## Setup Instructions 🚀

### 1. Prerequisites
- Python 3.9+ installed on your system
- An [Anthropic API Key](https://console.anthropic.com/) to enable Claude AI features

### 2. Local Installation

Clone this repository or use the directory directly, then create a virtual environment:

```powershell
# Create venv
python -m venv venv

# Activate venv (Windows)
.\venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 3. Environment Variables

Create a `.env` file based on `.env.example`:

```properties
ANTHROPIC_API_KEY=your_actual_anthropic_api_key_here
```

### 4. Running the App

Start the Streamlit application:

```powershell
streamlit run app.py
```

### 5. Access
- Go to `http://localhost:8501`
- To access Admin features (uploading PYQs, inserting solutions), log in with Username: `admin` and Password: `admin`.

## Deployment to Streamlit Cloud

1. Push this directory to a GitHub repository.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and click "New App".
3. Select your repository and set the main file path to `app.py`.
4. Before deploying, add the Anthropic API Key in **Advanced settings > Secrets** like this:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-xxxxxxxx"
   ```
5. Click **Deploy!**
