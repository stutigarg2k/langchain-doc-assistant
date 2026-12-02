from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

load_dotenv()

llm = ChatGroq(
model="openai/gpt-oss-20b", temperature=0
)


prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer using only this document:\n{document}"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

try:
    with open("company_policy.txt", "r") as file:
        document = file.read()

except FileNotFoundError:
    print("Error: company_policy.txt was not found.")
    exit()
    
chain = prompt | llm | StrOutputParser()

while True:
    question = input("\nAsk a question (or type 'exit'): ")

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



