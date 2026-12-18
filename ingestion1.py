
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings

from pymongo import MongoClient
import certifi

# OpenAI API Key
api_key = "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"

# Load PDF file
loader = PyPDFLoader("Python Programming.pdf")
documents = loader.load()

# Split PDF content into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs = text_splitter.split_documents(documents)

# Generate embeddings
embeddings = OpenAIEmbeddings(
    api_key=api_key
)

# Connect to MongoDB Atlas
client = MongoClient(
    "mongodb+srv://mp8200184_db_user:admin2508@cluster0.grwcdxh.mongodb.net/?appName=Cluster0",
    tls=True,
    tlsCAFile=certifi.where()
)

# Select database and collection
db = client["LDRPag"]
collection = db["textDoc"]

# Generate embeddings and store in MongoDB
for doc in docs:

    embedding = embeddings.embed_query(
        doc.page_content
    )

    document_data = {
        "text": doc.page_content,
        "embedding": embedding,
        "metadata": doc.metadata
    }

    collection.insert_one(document_data)

print("PDF documents inserted and stored in MongoDB.")
