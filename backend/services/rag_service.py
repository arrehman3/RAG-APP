import os
from typing import Dict, List
from dotenv import load_dotenv

load_dotenv()


class RAGService:
    """Retrieval-Augmented Generation service"""
    
    def __init__(self, vector_store):
        self.vector_store = vector_store
        
        # Initialize LLM
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            print("Warning: OPENAI_API_KEY not found. Using basic retrieval only.")
        
        # Create prompt template
        self.prompt_template = """You are a helpful assistant that answers questions based on the provided context.

Context from documents:
{context}

Question: {question}

Please provide a detailed answer based on the context above. If the context doesn't contain enough information to answer the question, say so. Use only the information from the context provided.

Answer:"""
    
    def query(self, query: str, top_k: int = 5) -> Dict[str, any]:
        """Process a query using RAG"""
        # Retrieve relevant documents
        retrieved_docs = self.vector_store.search(query, top_k=top_k)
        
        if not retrieved_docs:
            return {
                "answer": "I couldn't find any relevant information in the uploaded documents.",
                "sources": [],
                "query": query
            }
        
        # Format context from retrieved documents
        context = self._format_context(retrieved_docs)
        
        # Generate answer
        if self.api_key:
            answer = self._generate_answer(query, context)
        else:
            # Fallback: return most relevant chunk
            answer = retrieved_docs[0]["text"][:500] + "..."
        
        # Format sources
        sources = self._format_sources(retrieved_docs)
        
        return {
            "answer": answer,
            "sources": sources,
            "query": query
        }
    
    def _format_context(self, retrieved_docs: List[Dict]) -> str:
        """Format retrieved documents into context string"""
        context_parts = []
        for i, doc in enumerate(retrieved_docs, 1):
            source = doc["metadata"].get("source", "Unknown")
            chunk_index = doc["metadata"].get("chunk_index", "?")
            context_parts.append(
                f"[Document {i}: {source}, Chunk {chunk_index}]\n{doc['text']}\n"
            )
        return "\n".join(context_parts)
    
    def _generate_answer(self, query: str, context: str) -> str:
        """Generate answer using LLM"""
        if not self.api_key:
            return "OpenAI API key not configured. Please add OPENAI_API_KEY to your .env file for AI-generated answers."
        
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.api_key)
            
            prompt = self.prompt_template.format(context=context, question=query)
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that answers questions based on provided context."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            return response.choices[0].message.content.strip()
        except ImportError:
            return "OpenAI library not properly installed. Please run: pip install openai"
        except Exception as e:
            return f"Error generating answer: {str(e)}. Here's the most relevant context: {context[:500]}"
    
    def _format_sources(self, retrieved_docs: List[Dict]) -> List[Dict]:
        """Format sources for response"""
        sources = []
        seen_sources = set()
        
        for doc in retrieved_docs:
            source = doc["metadata"].get("source", "Unknown")
            if source not in seen_sources:
                sources.append({
                    "source": source,
                    "chunk_index": doc["metadata"].get("chunk_index"),
                    "text_preview": doc["text"][:200] + "..." if len(doc["text"]) > 200 else doc["text"],
                    "relevance_score": 1 - doc.get("distance", 1.0) if doc.get("distance") else None
                })
                seen_sources.add(source)
        
        return sources

