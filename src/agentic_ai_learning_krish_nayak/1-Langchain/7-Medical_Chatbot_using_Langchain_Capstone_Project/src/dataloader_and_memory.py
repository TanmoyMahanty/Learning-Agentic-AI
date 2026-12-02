import os
from dotenv import load_dotenv
from pathlib import Path 
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Step-1 Loading the data
Data_Path = Path(r"src\agentic_ai_learning_krish_nayak\1-Langchain\7-Medical_Chatbot_using_Langchain_Capstone_Project\data")

def load_pdf_files(data_path):
    all_docs = []
    for pdf_file in data_path.glob("*.pdf"):
        loader = PyPDFLoader(file_path=str(pdf_file))
        docs = loader.load()
        all_docs.extend(docs)
        
    return all_docs

docs = load_pdf_files(Data_Path)
# print("Number of PDF pages:", len(docs))

# Step-2: Creating chucks
def create_chunks(extracted_data):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, 
                                                   chunk_overlap=50)
    text_chunks = text_splitter.split_documents(extracted_data)
    return text_chunks

text_chunks = create_chunks(extracted_data=docs)
# print("Length of Text Chunks: ",len(text_chunks) )

#Step 3: create vector embeddings 
def get_embedding_model():
    embedding_model = HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5",
                                            encode_kwargs = {
                                                "normalize_embeddings" : True
                                            })
    return embedding_model 
embedding_model = get_embedding_model()

# step-4: Store the Embeddings in FAISS
DB_FAISS_PATH = Path(r"D:\Tanmoy\Python_Projects_Self_learn\Agentic_AI_Learning_Krish_Nayak\src\agentic_ai_learning_krish_nayak\1-Langchain\7-Medical_Chatbot_using_Langchain_Capstone_Project\vectorstore_FAISS-DB")
db = FAISS.from_documents(text_chunks, embedding_model)
db.save_local(str(DB_FAISS_PATH))
