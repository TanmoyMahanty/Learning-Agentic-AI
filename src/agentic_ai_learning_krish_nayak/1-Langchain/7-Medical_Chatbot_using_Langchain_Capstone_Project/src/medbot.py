import os
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain.chat_models import init_chat_model
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
model = "groq:openai/gpt-oss-120b"
DB_FAISS_PATH = Path(r"D:\Tanmoy\Python_Projects_Self_learn\Agentic_AI_Learning_Krish_Nayak\src\agentic_ai_learning_krish_nayak\1-Langchain\7-Medical_Chatbot_using_Langchain_Capstone_Project\vectorstore_FAISS-DB")
@st.cache_resource
def get_vectorstore():
    embedding_model = HuggingFaceEmbeddings(model_name ="BAAI/bge-small-en-v1.5")
    db = FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)
    return db

def set_custom_prompt(custom_prompt_template):
    prompt = PromptTemplate(template=custom_prompt_template , input_variables=["context","question"])
    return prompt

def load_llm(model):
    llm_model = init_chat_model(model= model,
                                temperature = 0.2,
                                max_retries= 3,
                                max_tokens = 512)
    return llm_model

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs )

def main():
    st.title("Ask Medibot")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    for message in st.session_state.messages:
        st.chat_message(message['role']).markdown(message['content'])
    
    prompt = st.chat_input("Pass your prompt here")
    
    if prompt:
        st.chat_message('user').markdown(prompt)
        st.session_state.messages.append(
            {'role':'user', 
             'content': prompt}
            )
        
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
        try:
            vectorstore = get_vectorstore()
            if vectorstore is None:
                st.error("Failed to load the vector store")
                return
            
            retriever  = vectorstore.as_retriever(search_kwargs={"k":3}) 
            
            prompt_template = set_custom_prompt(custom_prompt_template)  
            
            llm_model = load_llm(model)
            
            rag_chain = (
                {"context": retriever | format_docs, "question": RunnablePassthrough()}
                |prompt_template
                |llm_model
                |StrOutputParser()
            )
            response = rag_chain.invoke(prompt)
            st.chat_message('assistant').markdown(response)
            st.session_state.messages.append(
                {'role' : 'assistant', 
                'content' : response}
                )
        
        except Exception as e:
            st.error(f"Error: {str(e)}")   
        

if __name__ == "__main__":
    main()