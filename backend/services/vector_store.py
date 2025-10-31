import os
import uuid
from typing import List, Dict, Optional
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import numpy as np


class VectorStore:
    """Manage vector embeddings and similarity search using ChromaDB"""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        # Initialize ChromaDB
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="rag_documents",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Initialize embedding model
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Document tracking
        self.documents_metadata = {}
    
    def add_documents(self, chunks: List[Dict[str, str]], filename: str) -> str:
        """Add document chunks to vector store"""
        document_id = str(uuid.uuid4())
        
        texts = [chunk["text"] for chunk in chunks]
        metadatas = []
        ids = []
        
        for i, chunk in enumerate(chunks):
            chunk_id = f"{document_id}_{i}"
            ids.append(chunk_id)
            metadatas.append({
                **chunk["metadata"],
                "document_id": document_id,
                "chunk_id": chunk_id
            })
        
        # Generate embeddings
        embeddings = self.embedding_model.encode(texts).tolist()
        
        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        
        # Track document
        self.documents_metadata[document_id] = {
            "filename": filename,
            "chunk_count": len(chunks),
            "uploaded_at": str(uuid.uuid1().time)
        }
        
        return document_id
    
    def search(self, query: str, top_k: int = 5, filter_dict: Optional[Dict] = None) -> List[Dict]:
        """Search for similar documents"""
        # Generate query embedding
        query_embedding = self.embedding_model.encode(query).tolist()
        
        # Search
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=filter_dict
        )
        
        # Format results
        formatted_results = []
        if results['documents'] and len(results['documents'][0]) > 0:
            for i in range(len(results['documents'][0])):
                formatted_results.append({
                    "text": results['documents'][0][i],
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i] if 'distances' in results else None
                })
        
        return formatted_results
    
    def list_documents(self) -> List[Dict]:
        """List all uploaded documents"""
        return [
            {"id": doc_id, **metadata}
            for doc_id, metadata in self.documents_metadata.items()
        ]
    
    def delete_document(self, document_id: str) -> bool:
        """Delete a document and all its chunks"""
        if document_id not in self.documents_metadata:
            return False
        
        # Get all chunks for this document
        results = self.collection.get(
            where={"document_id": document_id}
        )
        
        if results['ids']:
            self.collection.delete(ids=results['ids'])
        
        # Remove from tracking
        del self.documents_metadata[document_id]
        
        return True
    
    def clear_all(self):
        """Clear all documents (for testing/reset)"""
        self.collection.delete()
        self.documents_metadata = {}

