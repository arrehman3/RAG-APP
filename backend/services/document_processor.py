import os
import io
import re
from typing import List, Dict
import PyPDF2
import docx


class DocumentProcessor:
    """Process various document types and split them into chunks"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def process_document(self, file_content: bytes, filename: str) -> List[Dict[str, str]]:
        """Process document based on file extension"""
        file_ext = os.path.splitext(filename)[1].lower()
        
        if file_ext == '.pdf':
            text = self._extract_pdf(file_content)
        elif file_ext in ['.docx', '.doc']:
            text = self._extract_docx(file_content)
        elif file_ext in ['.txt', '.md']:
            text = file_content.decode('utf-8')
        else:
            # Try to decode as text
            try:
                text = file_content.decode('utf-8')
            except:
                raise ValueError(f"Unsupported file type: {file_ext}")
        
        # Split text into chunks
        chunks = self._split_text(text)
        
        # Create chunk metadata
        chunk_metadata = []
        for i, chunk in enumerate(chunks):
            chunk_metadata.append({
                "text": chunk,
                "metadata": {
                    "source": filename,
                    "chunk_index": i,
                    "total_chunks": len(chunks)
                }
            })
        
        return chunk_metadata
    
    def _extract_pdf(self, file_content: bytes) -> str:
        """Extract text from PDF"""
        pdf_file = io.BytesIO(file_content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        
        return text
    
    def _extract_docx(self, file_content: bytes) -> str:
        """Extract text from DOCX"""
        doc_file = io.BytesIO(file_content)
        doc = docx.Document(doc_file)
        
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        
        return text
    
    def _split_text(self, text: str) -> List[str]:
        """Split text into chunks with overlap"""
        # First, try to split by paragraphs
        paragraphs = re.split(r'\n\s*\n', text)
        
        chunks = []
        current_chunk = ""
        
        for paragraph in paragraphs:
            paragraph = paragraph.strip()
            if not paragraph:
                continue
            
            # If adding this paragraph would exceed chunk size
            if len(current_chunk) + len(paragraph) + 1 > self.chunk_size and current_chunk:
                chunks.append(current_chunk.strip())
                
                # Start new chunk with overlap
                if self.chunk_overlap > 0:
                    overlap_text = current_chunk[-self.chunk_overlap:] if len(current_chunk) > self.chunk_overlap else current_chunk
                    current_chunk = overlap_text + "\n" + paragraph
                else:
                    current_chunk = paragraph
            else:
                if current_chunk:
                    current_chunk += "\n" + paragraph
                else:
                    current_chunk = paragraph
            
            # If a single paragraph is larger than chunk_size, split it further
            if len(current_chunk) > self.chunk_size:
                # Split by sentences
                sentences = re.split(r'(?<=[.!?])\s+', current_chunk)
                temp_chunk = ""
                
                for sentence in sentences:
                    if len(temp_chunk) + len(sentence) + 1 > self.chunk_size and temp_chunk:
                        chunks.append(temp_chunk.strip())
                        temp_chunk = sentence
                    else:
                        temp_chunk += " " + sentence if temp_chunk else sentence
                
                current_chunk = temp_chunk
        
        # Add the last chunk
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
        
        # Ensure all chunks are within size limit
        final_chunks = []
        for chunk in chunks:
            if len(chunk) <= self.chunk_size:
                final_chunks.append(chunk)
            else:
                # Force split if still too large
                words = chunk.split()
                temp = ""
                for word in words:
                    if len(temp) + len(word) + 1 > self.chunk_size and temp:
                        final_chunks.append(temp.strip())
                        temp = word
                    else:
                        temp += " " + word if temp else word
                if temp.strip():
                    final_chunks.append(temp.strip())
        
        return final_chunks if final_chunks else [text]

