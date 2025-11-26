
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# Load environment variables
load_dotenv()

# Initialize LLM
model = ChatOpenAI()

# Initialize JSON Output Parser
parser = JsonOutputParser()

# Pass format instructions to the prompt
template = PromptTemplate(
    template="Give me the name, age, and occupation of a famous personality.\n{format_instructions}",
    input_variables=[],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

chain = template | model | parser

chain_result = chain.invoke({})
print(chain_result)

