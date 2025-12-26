#Importing required libraries
import streamlit as st
from dotenv import load_dotenv 
import os 
import google.generativeai as genai 
from youtube_transcript_api import YouTubeTranscriptApi 

#Load the environment variables 
load_dotenv()

genai.configure(api_key= os.getenv("GGOGLE_API_KEY"))

#Prompt 
prompt="""You are Yotube video summarizer. You will be taking the transcript text
and summarizing the entire video and providing the important summary in points
within 250 words. Please provide the summary of the text given here:  """

#Getting transcript data from yt video 
def extract_transcript_details(youtube_video_url):
    try:
        video_id = youtube_video_url.split("=")[1]

        ytb_api = YouTubeTranscriptApi()
        transcript_text = ytb_api.fetch(video_id)
        transcript = ""
        for i in transcript_text:
            transcript += "" + i.text

        return transcript 
    
    except Exception as e:
        raise e
    
#Create summary based on the Prompt 
def generate_gemini_content(transcript_text, prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt+transcript_text)
    return response.text 

st.title("YouTube Transcript to Detailed Notes Converter")
youtube_link = st.text_input("Enter YouTube Video Link: ")

if youtube_link:
    video_id = youtube_link.split("=")[1]
    print(video_id) 
    st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg",  use_container_width=True)

if st.button("Get Detailed Notes:"):
    transcript_text = extract_transcript_details(youtube_link)

    if transcript_text:
        summary = generate_gemini_content(transcript_text, prompt)
        st.markdown("## Detailed Notes:")
        st.write(summary)


