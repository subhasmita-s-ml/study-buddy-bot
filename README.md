# Study Buddy

A chat app that turns study notes into quiz, flashcards or a simple explanation, and answers follow-up questions about the notes. Built with Python, Streamlit and the Google Gemini API.

[Live demo](https://study-buddy-bot.streamlit.app)

## Screenshot

![Screenshot](study-buddy-screenshot.png)

## Problem

Reading notes again and again is not an effective way to study. This app turns any notes into active practice: questions to answer, cards to review,or a beginner-friendly explanation.

## Features

- **Quiz:** 5 multiple-choice questions with the correct answer and a one-line explanation
- **Flashcards:** 8 short question and answer cards
- **Explain simply:** the notes rewritten in plain language with an everyday example
- **Follow-up chat:** ask questions about the notes, and the bot answers using only the notes

## How it works

1. The user pastes notes in the sidebar and chooses a mode
2. The app builds a prompt (one instruction per mode, plus the notes) and sends it to the Gemini API
3. The reply is shown as a chat message
4. For follow-up questions, the prompt includes the notes, the last few messages of the conversation, and the new question
5. The instructions tell the model to use only the notes, and to say so when the answer is not in them

## Tech stack

Python, Streamlit, Google Gemini API (`google-genai`)

## Security
The API key is stored in Streamlit secrets and is never saved in the code or in this repository.

## Limitations
- Needs an internet connection and depends on a third-party API, so the free tier's rate limits can slow or block answers.
- Quiz and flashcard quality depends on how clear and complete the notes are.
- The model can occasionally make mistakes, so answers should be checked against the original notes.
- Only the last few messages are sent as conversation history, so the bot can forget earlier parts of a long chat.
- Works with pasted text only (no PDF upload) and in English.
- Model names are retired from time to time and may need updating.

## Improvements
- Upload PDF notes
- Interactive quiz that checks the user's answers and keeps a score
- Download flashcards as a file
- Retrieval over longer documents (RAG)

## How to run
pip install -r requirements.txt
streamlit run app.py
Add your key in `.streamlit/secrets.toml`:
GEMINI_API_KEY = "your-key-here"

## Files

- `app.py` – the Streamlit chat app
- `requirements.txt` – libraries needed
- `study_buddy_bot.ipynb` – first tests of the API and the prompts
