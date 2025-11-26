from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import ResponseSchema, StructuredOutputParser

# Load API key from .env
load_dotenv()

# Initialize model
model = ChatOpenAI()

# 1. Define the output schema
name_schema = ResponseSchema(
    name="name",
    description="Name of the person"
)

age_schema = ResponseSchema(
    name="age",
    description="Age of the person"
)

job_schema = ResponseSchema(
    name="occupation",
    description="Job of the person"
)

# 2. Create Structured Output Parser
parser = StructuredOutputParser.from_response_schemas(
    [name_schema, age_schema, job_schema]
)

# 3. Get format instructions
format_instructions = parser.get_format_instructions()

# 4. Create Prompt Template
template = PromptTemplate(
    template="Give details of a famous person.\n{format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": format_instructions}
)

chains = template | model | parser

print(chains.invoke({}))
