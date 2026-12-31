
# AI Study Assistant 🤖

A beginner-friendly AI-powered terminal chatbot built using Python and Google's Gemini API. It helps college students understand programming concepts and answer study-related questions in simple English.

## Features

- Answers study-related questions using Gemini AI.
- Provides simple explanations.
- Supports multiple questions in one session.
- Handles empty user input.
- Type `quit` to exit the chatbot.
- Keeps the API key secure using environment variables.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv

## Project Structure

AI-Study-Assistant/
├── chatbot.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Study-Assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your API key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from Google AI Studio.

### 4. Run the chatbot

```bash
python chatbot.py
```

### 5. Exit

Type `quit` to close the chatbot.

## Example

You: What is Python?

AI: Python is a high-level, interpreted programming language...

## Security

The `.env` file is excluded from Git using `.gitignore`. Never upload or share your API key.

## Author

Govindu Gari Poojitha

B.Tech CSE Student

## 🚀 Live Demo

Try the application here:

👉 https://ai-study-assistant-ezxne6svfyrn4wmun37874.streamlit.app/

