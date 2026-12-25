from app.services.ingestion import load_file, chunk_documents
from app.rag.vectorstore import add_documents

docs = load_file("data/sample_kb/company_it_handbook.md")

chunk_docs = chunk_documents(docs)

add_documents(chunk_docs)


