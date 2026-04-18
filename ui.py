import streamlit as st
from youtube_agent import agent as youtube_agent

import streamlit as st
import pandas as pd

st.set_page_config(page_title="Youtube Video Analyzer", layout="centered")

st.title("YouTube Video Analyzer")

@st.cache_resource
def agent() :
    return youtube_agent


Agent = agent()
video_url = st.text_input("Enter YouTube Video URL", "")
st.button("Analyze Video")
if video_url and st.button:
    with st.spinner("Analyzing video..."):
        response = Agent.run(f"Summarize this video {video_url}", markdown=True)
    st.write(response.content)