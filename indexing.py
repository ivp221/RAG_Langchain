import os
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from filereader import read_multiple_paths

load_dotenv()
embeddings = OpenAIEmbeddings(model = "text-embedding-3-large", 
                            api_key=os.getenv("AICREDITS_API_KEY"),
                            base_url="https://api.aicredits.in/v1")
vector_store = InMemoryVectorStore(embeddings)
DOC_PATHS = ["pdfs/root_mind.pdf"]
docs = read_multiple_paths(DOC_PATHS)
text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
all_splits = text_splitter.split_documents(docs)
print(f"Split Documentation into {len(all_splits)}")
vector_store.add_documents(documents=all_splits)
print(f"indexed {len(all_splits)} chunks")