"""Minimal, local-only demonstration of a RAG pipeline (toy implementations)."""
import os

def ingest(pdf_paths):
    # Placeholder: read pdfs and split into small chunks
    return [("doc1", "This is a sample chunk.")]

def embed(chunks):
    # Toy embeddings: use length
    return [len(c[1]) for c in chunks]

def retrieve(q, chunks, embeddings):
    # Toy retrieval: return first chunk if any token matches
    return [chunks[0]] if chunks else []

def answer(q, retrieved):
    if not retrieved:
        return "No evidence found for the query."
    return f"Found: {retrieved[0][1]}"
