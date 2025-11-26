from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# Load environment variables
load_dotenv()

# Initialize model
model = ChatOpenAI()

# 1. Define Pydantic Model
class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(ge=18, description="Age of the person")
    city: str = Field(description="Name of the city where the person lives")

# 2. Create Pydantic Output Parser
parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Give me the name, age and city of a famous personality from {place}.\n{format_instructions}",
    input_variables=["place"],
    validate_template=True,
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

# 3. Create prompt
prompt = template.invoke({"place": "India"})

# 4. Call LLM
result = model.invoke(prompt)

# 5. Parse into Pydantic Model
person = parser.parse(result.content)

# 6. Print final structured output
print(person)
print(type(person))
