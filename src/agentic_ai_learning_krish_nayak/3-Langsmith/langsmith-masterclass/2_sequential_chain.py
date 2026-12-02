from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model
import os
os.environ["LANGSMITH_PROJECT"] = "Sequential LLM Application" 
load_dotenv()

prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text \n {text}',
    input_variables=['text']
)

model_1 = init_chat_model("groq:openai/gpt-oss-120b", temperature=0.2)
model_2 = init_chat_model("groq:qwen/qwen3.8-27b", temperature=0.3)

parser = StrOutputParser()

chain = prompt1 | model_1 | parser | prompt2 | model_2 | parser

#Adding tags and metadata to the chain for better tracking in langsmith
config = {
    'run_name': 'Sequential LLM Application',
    "tags" : ["LLM app", "Report Generation", "Summary Generation"],
    "metadata" : {
        "model_1" : "groq:openai/gpt-oss-120b",
        "model_1_temperature": 0.2,
        "model_2": "qwen/qwen3.8-27b",
        "model_2_temperature": 0.3
    }
}

result = chain.invoke({'topic': 'Unemployment in India'}, config = config)

print(result)
