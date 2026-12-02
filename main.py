
import sys

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from pathlib import Path


def load_document(filename):
    suffix = Path(filename).suffix

    if not suffix:
        filename += ".txt"
    elif suffix.lower() != ".txt":
        raise ValueError("Please provide a .txt file.")

    with open(filename, "r") as file:
        document = file.read()

    if not document.strip():
        raise ValueError("The document is empty.")

    return document


def main():
    load_dotenv()

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Answer using only this document:\n{document}"),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}")
    ])

    filename = input("Enter document filename: ")

    try:
        document = load_document(filename)

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")
        sys.exit(1)

    chain = prompt | llm | StrOutputParser()

    history = []

    while True:
        question = input("\nAsk a question (or type 'exit'): ")

        if not question.strip():
            print("Please enter a question.")
            continue

        if question.lower() == "exit":
            break

        response = ""

        for chunk in chain.stream({
            "document": document,
            "history": history,
            "question": question
        }):
            print(chunk, end="", flush=True)
            response += chunk

        print()

        history.append(("human", question))
        history.append(("ai", response))


if __name__ == "__main__":
    main()




