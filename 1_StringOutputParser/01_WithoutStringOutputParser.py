# Use Case: Communicating with an LLM in Two Steps (Report → Summary)
# 🎯 Objective

# We want to interact with the same LLM twice for a single task:

# First Call:
# Send a topic to the LLM and get a detailed report.

# Second Call:
# Send that detailed report back to the LLM and ask it to summarize the report in 5 lines.

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()  # take environment variables from .env.
from langchain_core.prompts import PromptTemplate

model = ChatOpenAI()

template1=PromptTemplate(
    input_variables=["topic"],
    template="Provide a detailed report on the following topic : {topic}",
    validate_template=True
)

template2=PromptTemplate(
    input_variables=["report"], 
    template="Summarize the following report in 5 lines : {report}",
      validate_template=True
)

prompt1=template1.invoke({'topic':"Artificial Intelligence in Healthcare"})

result=model.invoke(prompt1)
print("Detailed Report:\n", result.content)

prompt2=template2.invoke({'report':result.content})
summary=model.invoke(prompt2)
print("\nSummary in 5 lines:\n", summary.content)
