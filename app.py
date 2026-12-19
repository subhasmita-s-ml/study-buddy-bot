import streamlit as st
from google import genai
MODEL_NAME = "gemini-3.5-flash-lite"
PROMPTS = {
    "Quiz": (
        "You are a study buddy. From the notes below, write 5 multiple-choice "
        "questions. Give 4 options (A to D) for each, and put the correct answer "
        "and a one-line explanation after each question. Use only the notes."
    ),
    "Flashcards": (
        "You are a study buddy. From the notes below, make 8 flashcards. "
        "Format each as 'Q: ...' and 'A: ...' on separate lines. "
        "Keep answers short. Use only the notes."
    ),
    "Explain simply": (
        "You are a friendly tutor. Explain the notes below in simple words, "
        "as if to a beginner. Use short paragraphs and one everyday example. "
        "Use only the notes."
    ),
}
st.set_page_config(page_title="Study Buddy", layout="centered")
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}

    .stApp, [data-testid="stHeader"], [data-testid="stBottom"],
    [data-testid="stBottom"] > div {
        background-color: #FFFFFF !important;
    }
    [data-testid="stSidebar"], [data-testid="stSidebar"] > div {
        background-color: #F3F4F6 !important;
    }
    .stApp, .stApp p, .stApp label, .stApp span, .stApp li,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
        color: #1F2937 !important;
    }
    h1 {font-size: 1.6rem !important; font-weight: 600 !important;}

    /* Buttons */
    .stButton > button {
        background-color: #1E3A5F !important;
        border: 1px solid #1E3A5F !important;
        border-radius: 6px !important;
        width: 100%;
    }
    .stButton > button p, .stButton > button span {color: #FFFFFF !important;}
    .stButton > button:hover {background-color: #16304F !important;}

    /* Inputs */
    [data-baseweb="textarea"], [data-baseweb="base-input"], [data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border-color: #D1D5DB !important;
    }
    textarea, input {
        background-color: #FFFFFF !important;
        color: #1F2937 !important;
    }

    /* Chat bubbles */
    [data-testid="stChatMessage"] {
        background-color: #F9FAFB !important;
        border: 1px solid #E5E7EB;
        border-radius: 8px;
        padding: 0.8rem 1rem;
    }
    [data-testid="stChatInput"] {
        background-color: #FFFFFF !important;
        border: 1px solid #D1D5DB !important;
        border-radius: 8px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Study Buddy")

if "messages" not in st.session_state:
    st.session_state.messages = []
api_key = None
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

with st.sidebar:
    st.header("Your notes")
    notes = st.text_area("Paste your notes:", height=250)
    mode = st.radio("What do you want?", list(PROMPTS.keys()))
    generate = st.button("Generate")
    if api_key is None:
        api_key = st.text_input("Gemini API key", type="password")
    if st.button("Clear chat"):
        st.session_state.messages = []
def ask(prompt):
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
        return response.text
    except Exception:
        return "Sorry, I could not get an answer. Check the API key, or wait a minute and try again."


def ready():
    if not api_key:
        st.warning("Add your API key in the sidebar.")
        return False
    if notes.strip() == "":
        st.warning("Paste some notes in the sidebar first.")
        return False
    return True
if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(
            "Hello. Paste your notes in the sidebar, choose a mode and click **Generate**." 
            " After that, you can ask me questions about your notes.")

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])


if generate and ready():
    st.session_state.messages.append(
        {"role": "user", "content": mode + " from my notes"}
    )
    with st.spinner("Thinking..."):
        reply = ask(PROMPTS[mode] + "\n\nNOTES:\n" + notes)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()

question = st.chat_input("Ask a question about your notes")
if question and ready():
    history = ""
    for m in st.session_state.messages[-6:]:
        history += m["role"].capitalize() + ": " + m["content"] + "\n"
    prompt = (
        "You are a friendly study buddy. Answer using only the notes below. "
        "If the answer is not in the notes, say so.\n\nNOTES:\n" + notes
        + "\n\nCONVERSATION SO FAR:\n" + history
        + "\nStudent question: " + question
    )
    st.session_state.messages.append({"role": "user", "content": question})
    with st.spinner("Thinking..."):
        reply = ask(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()