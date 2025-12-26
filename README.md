### End To End Youtube Video Transcribe Summarizer LLM App With Google Gemini and Streamlit

🎬 YouTube Video Transcript Summarizer

In this project I have built an end to end YouTube video summarizer LLM app with Google Gemini and Streamlit. The application fetches video transcripts and then summarizes the video using the LLM.

🚀 Features
🔹 1. Automatic YouTube Transcript Extraction

- Retrieves video transcripts using YouTube Transcript APIs

- Supports multi-language transcripts

🔹 2. Google Gemini-Powered Summaries & Analysis

Using google-genai, the app can generate:

- Short, medium, or long summaries

- Bullet-point notes

- Simplified explanations of complex topics

- Rewritten or expanded versions of the content

🔹 3. Streamlit User Interface

- Input box for YouTube URL

- Dropdown options for summary type

- Real-time output


🛠️ Key Technologies
### Tool/Library
- Google Gemini (google-genai)	=> LLM for summarization & processing
- Streamlit => Web UI framework
- YouTube Transcript API / pytube => Fetches video transcript
- Python 3.11+ version => Programming language
- dotenv (.env) => Secure API key handling

⚙️ Setup & Installation

1️⃣ Clone the Repository
```bash
git clone <repository_url>
cd <repository_name>
```

2️⃣ Create and Activate Virtual Environment

Using uv (recommended):
```bash
pip install uv
uv venv

### Activate:

### Mac/Linux:
source .venv/bin/activate

### Windows
.venv\Scripts\activate

```

3️⃣ Install Dependencies
```bash
uv add -r requirements.txt
```

4️⃣ Add Your Google API Key

### Create a .env file in the root folder:
```bash
GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

▶️ How to Run the App
```bash
streamlit run app.py
```
### Streamlit will automatically open your browser.

🎯 How to Use

1. Go to YouTube
2. Search for the video you want to summarize
3. Right click on the video then click on copy link
4. Paste the link on the input box of the app then, click on Enter to apply
5. You will see the video thumbnail
6. Click on Get Summary

