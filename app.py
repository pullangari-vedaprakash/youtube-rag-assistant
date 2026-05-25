import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
from groq import Groq
import os
import re

# Load ENV
load_dotenv()

# Groq Client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Streamlit Config
st.set_page_config(
    page_title="YouTube RAG Assistant",
    page_icon="🎥",
    layout="centered"
)

# CSS
st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

h1,h2,h3,p {
    color: white;
}

.stTextInput input {
    background-color: #262730;
    color: white;
    border-radius: 10px;
}

.stButton button {
    background-color: #FF4B4B;
    color: white;
    border-radius: 10px;
    width: 100%;
    height: 3em;
    font-weight: bold;
}

.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("YouTube RAG Assistant")
st.write("Ask questions from YouTube videos using AI")

# Extract Video ID
def extract_video_id(url):

    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"

    match = re.search(pattern, url)

    if match:
        return match.group(1)

    return None

# Get Transcript
def get_transcript(video_id):

    try:
        api = YouTubeTranscriptApi()

        transcript = api.fetch(video_id)

        text = " ".join(
            [item.text for item in transcript]
        )

        return text

    except Exception as e:
        st.error(f"Transcript Error: {e}")
        return None

# Create Vector Store
def create_vector_store(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    docs = [
        Document(page_content=chunk)
        for chunk in chunks
    ]

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_documents(
        docs,
        embeddings
    )

    return vector_store

# LLM Function
def ask_llm(prompt):

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return completion.choices[0].message.content

# Generate Summary
def generate_summary(text):

    prompt = f"""
    Summarize this YouTube transcript in clear bullet points.

    Transcript:
    {text[:5000]}
    """

    return ask_llm(prompt)

# Ask Questions
def ask_question(vector_store, question):

    docs = vector_store.similarity_search(
        question,
        k=4
    )

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
    Answer the question based only on the context below.

    Context:
    {context}

    Question:
    {question}
    """

    return ask_llm(prompt)

# Input
youtube_url = st.text_input(
    "Enter YouTube URL"
)

if youtube_url:

    video_id = extract_video_id(
        youtube_url
    )

    if video_id:

        st.success(f"Video ID: {video_id}")

        # Transcript
        with st.spinner("Fetching transcript..."):

            transcript_text = get_transcript(
                video_id
            )

        if transcript_text:

            st.success(
                "Transcript fetched successfully!"
            )

            # Vector DB
            with st.spinner(
                "Processing video..."
            ):

                vector_store = create_vector_store(
                    transcript_text
                )

            st.success(
                "Video processed successfully!"
            )

            # Summary
            st.subheader(
                "Video Summary"
            )

            with st.spinner(
                "Generating summary..."
            ):

                summary = generate_summary(
                    transcript_text
                )

            st.write(summary)

            # Questions
            st.subheader(
                "Ask Questions"
            )

            question = st.text_input(
                "Ask something about the video"
            )

            if question:

                with st.spinner(
                    "Generating answer..."
                ):

                    answer = ask_question(
                        vector_store,
                        question
                    )

                st.write(answer)

    else:
        st.error("Invalid YouTube URL")