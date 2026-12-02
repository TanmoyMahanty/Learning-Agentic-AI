import os 
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain.chat_models import init_chat_model
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
huggingface_api_key =  os.getenv("HF_TOKEN")

#Step-1: Setting up the LLM
model = "groq:openai/gpt-oss-120b"
def load_llm(model):
    llm_model = init_chat_model(model=model,
                            temperature = 0.2,
                            max_retries = 3,
                            max_tokens = 512)
    return llm_model

llm_model = load_llm(model)

#Step-2: Connect LLM with the FAISS_DB and create a chain
custom_prompt_template = """
You are a medical question-answering assistant.

Answer the user's question using only the information provided in the context.

If the answer cannot be found in the context, say:
"I don't know based on the provided information."

Do not make up, assume, or add information that is not supported by the context.

Context:
{context}

Question:
{question}

Start the answer immediately without small talk or unnecessary introduction.
"""
db_faiss_path = Path(r"D:\Tanmoy\Python_Projects_Self_learn\Agentic_AI_Learning_Krish_Nayak\src\agentic_ai_learning_krish_nayak\1-Langchain\7-Medical_Chatbot_using_Langchain_Capstone_Project\vectorstore_FAISS-DB")

def set_prompt_template(custom_prompt_template):
    prompt = PromptTemplate(template=custom_prompt_template, input_variables=["context","question"])
    return prompt
prompt = set_prompt_template(custom_prompt_template)

embedding_model = HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5")
db = FAISS.load_local(db_faiss_path, embedding_model, allow_dangerous_deserialization=True)

#Step-3: Creating an helper function:
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs )
    
#Step 4: Setting the retriever
retriever = db.as_retriever(search_kwargs={"k":3}) 

#Step 5: Setting up the rag chain
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    |prompt
    |llm_model
    |StrOutputParser()
)

#Step 6: Invoking the Rag Chain
response = rag_chain.invoke(
    "What are the symptoms of diabetes?"
)

print(response)