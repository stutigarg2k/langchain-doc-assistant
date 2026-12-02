# Document Q&A Assistant using LangChain

A simple conversational document question-answering application built using LangChain and Groq. Users can load a text document, ask questions about its contents, and receive streamed responses while maintaining conversation history.

## Features

- Load external `.txt` documents.
- Automatically add the `.txt` extension when omitted.
- Ask questions in natural language.
- Generate answers using the document as context.
- Maintain conversation history during a session.
- Stream responses as they are generated.
- Validate document inputs and handle errors.
- Automated tests using pytest.

## Tech Stack

- Python
- LangChain
- Groq API
- LCEL (LangChain Expression Language)
- pytest

## Project Structure

```text
langchain-doc-assistant/
│
├── main.py
├── test_main.py
├── company_policy.txt
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd langchain-doc-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project directory using `.env.example` as a template.

Add your Groq API key:

```text
GROQ_API_KEY=your_actual_api_key
```

Never commit your actual `.env` file.

### 5. Run the application

```bash
python main.py
```

Enter a `.txt` filename when prompted, then ask questions about its contents.

Type `exit` to end the conversation.

## Running Tests

Run the automated tests using:

```bash
pytest -v
```

## How It Works

1. The application loads and validates a text document.
2. A ChatPromptTemplate combines the document, conversation history, and user's question.
3. An LCEL chain passes the formatted prompt to the Groq-hosted language model.
4. StrOutputParser converts the response into plain text.
5. Streaming displays the answer in chunks.
6. Conversation history stores previous questions and answers for subsequent interactions.

## Current Limitations

- Supports plain `.txt` documents only.
- The entire document is included in each LLM request.
- Conversation history is stored in memory and resets when the application closes.
- Large documents may exceed the model's context window.
- This project does not implement Retrieval-Augmented Generation (RAG).

## Future Improvements

- Support PDF and DOCX documents.
- Implement RAG for large documents.
- Add persistent conversation history.
- Evaluate answer quality and retrieval performance.

## Author

Built as a hands-on project to learn LangChain, LCEL, prompt engineering, and conversational AI.
