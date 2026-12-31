# AI Study Assistant 🤖

An AI-powered study assistant built using Python and Google's Gemini API. It helps college students understand programming concepts and answer study-related questions through simple explanations.

## 🚀 Live Demo

Try the application here:

👉 [Open AI Study Assistant](https://ai-study-assistant-ezxne6svfyrn4wmun37874.streamlit.app/)

## ✨ Features

- Answers study-related questions using Gemini AI.
- Provides simple and easy-to-understand explanations.
- Supports multiple questions.
- User-friendly web interface.
- Terminal-based chatbot support.
- Handles empty user input.
- Secure API key management using environment variables and Streamlit Secrets.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Streamlit
- python-dotenv

## 📁 Project Structure

```text
AI-Study-Assistant/
│
├── app.py
├── chatbot.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vpoojitha119-cmyk/AI-Study-Assistant.git
cd AI-Study-Assistant
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure your API key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 4. Run the web application

```bash
python -m streamlit run app.py
```

### 5. Run the terminal chatbot

```bash
python chatbot.py
```

Type `quit` to exit the terminal chatbot.

## 💡 Example

**You:** What is Python?

**AI:** Python is a high-level, interpreted programming language known for its simple syntax and readability.

## 🔒 Security

- The `.env` file is excluded from Git using `.gitignore`.
- The API key is securely configured through Streamlit Secrets for deployment.
- Never upload or share your API key.

## 👩‍💻 Author

**Govindu Gari Poojitha**

B.Tech CSE Student  
Mohan Babu University
