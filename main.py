from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

load_dotenv()

llm = ChatGroq(
model="openai/gpt-oss-20b", temperature=0
)

document = """
Employees are entitled to 12 casual leaves per year.
Unused casual leaves cannot be carried forward.
Employees must apply for leave at least 2 days in advance.

"""
history = []

prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer using only this document:\n{document}"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()
while True:
    question = input("\nAsk a question (or type 'exit'): ")

    if question.lower() == "exit":
        break

    response = chain.invoke({
        "document": document,
        "history": history,
        "question": question
    })

    print(response)

    history.append(("human", question))
    history.append(("ai", response))



