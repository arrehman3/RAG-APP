# 🤖 RAG Application

A modern, full-stack **Retrieval-Augmented Generation (RAG)** application that enables users to upload documents, process them into searchable vector embeddings, and query them using natural language with AI-powered responses.

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [How RAG Works](#how-rag-works)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **📄 Multi-format Document Support**: Upload and process PDF, DOCX, TXT, and Markdown files
- **🔍 Intelligent Document Processing**: Automatic text extraction and smart chunking
- **🧠 Vector Embeddings**: Transform documents into searchable vector representations using Sentence Transformers
- **💬 Natural Language Queries**: Ask questions in plain English about your documents
- **🎯 Context-Aware Responses**: Get answers with source citations and relevance scores
- **🖥️ Modern UI**: Beautiful, responsive React interface with drag-and-drop file upload
- **📊 Document Management**: View, manage, and delete uploaded documents
- **🚀 Fast API**: High-performance FastAPI backend with async support

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (React)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │  Document    │  │     Chat     │  │   Document       │  │
│  │   Upload     │  │  Interface   │  │     List         │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
└──────────────────────────┬───────────────────────────────────┘
                           │ HTTP/REST
┌──────────────────────────▼───────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Document Processor                         │ │
│  │  • Text Extraction (PDF, DOCX, TXT)                    │ │
│  │  • Text Chunking (Recursive Character Splitter)        │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Vector Store (ChromaDB)                    │ │
│  │  • Embedding Generation (Sentence Transformers)         │ │
│  │  • Similarity Search (Cosine Similarity)                │ │
│  │  • Persistent Storage                                    │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              RAG Service                                 │ │
│  │  • Retrieval (Top-K Similar Chunks)                     │ │
│  │  • Generation (OpenAI GPT-3.5-turbo)                    │ │
│  │  • Context Formation & Answer Synthesis                 │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **ChromaDB**: Open-source vector database for embeddings
- **Sentence Transformers**: Pre-trained embedding models (`all-MiniLM-L6-v2`)
- **OpenAI API**: GPT-3.5-turbo for text generation (via OpenAI Python SDK)
- **PyPDF2**: PDF text extraction
- **python-docx**: DOCX text extraction

### Frontend
- **React 18**: Modern UI library
- **TypeScript**: Type-safe JavaScript
- **Vite**: Fast build tool and dev server
- **Axios**: HTTP client for API requests
- **Lucide React**: Icon library
- **CSS3**: Modern styling with gradients and animations

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9+** (recommended: 3.10 or 3.11)
- **Node.js 18+** and **npm** or **yarn**
- **OpenAI API Key** (optional but recommended for best results)
- **Git** (for cloning the repository)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "RAG APP"
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install
# or
yarn install
```

### 4. Environment Configuration

Create a `.env` file in the `backend` directory:

```bash
cd backend
touch .env
```

Add your OpenAI API key (optional but recommended):

```env
OPENAI_API_KEY=your_openai_api_key_here
```

**Note**: If you don't provide an OpenAI API key, the app will still work but will return retrieved document chunks directly instead of generating AI-powered answers.

## ⚙️ Configuration

### Backend Configuration

The backend server runs on `http://localhost:8000` by default. You can modify this in `backend/main.py`:

```python
uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Frontend Configuration

The frontend runs on `http://localhost:3000` by default. The Vite proxy is configured to forward `/api` requests to the backend. Configuration is in `frontend/vite.config.ts`.

### Vector Database

ChromaDB stores embeddings in the `backend/chroma_db` directory (created automatically). This directory persists data between server restarts.

### Document Processing Settings

You can adjust chunking parameters in `backend/services/document_processor.py`:

```python
chunk_size=1000,      # Characters per chunk
chunk_overlap=200      # Overlap between chunks
```

## 💻 Usage

### Starting the Application

#### 1. Start the Backend Server

```bash
cd backend
# Make sure your virtual environment is activated
python main.py
```

Or using uvicorn directly:

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`. API documentation (Swagger UI) is available at `http://localhost:8000/docs`.

#### 2. Start the Frontend Development Server

```bash
cd frontend
npm run dev
# or
yarn dev
```

The frontend will be available at `http://localhost:3000`.

### Using the Application

1. **Upload Documents**: 
   - Click the upload area or drag and drop files
   - Supported formats: PDF, DOCX, TXT, MD
   - Documents are automatically processed and stored

2. **Ask Questions**:
   - Type your question in the chat interface
   - The system will retrieve relevant chunks and generate an answer
   - View source citations and relevance scores

3. **Manage Documents**:
   - View all uploaded documents in the sidebar
   - Delete documents you no longer need
   - Refresh the document list

### Example Queries

- "What is this document about?"
- "Summarize the main points"
- "What are the key findings?"
- "Explain the methodology used"
- "What are the recommendations?"

## 📚 API Documentation

### Endpoints

#### `GET /`
Health check endpoint.

**Response:**
```json
{
  "message": "RAG Application API",
  "status": "running"
}
```

#### `GET /health`
Health status endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

#### `POST /upload`
Upload and process a document.

**Request:** Multipart form data with `file` field

**Response:**
```json
{
  "message": "Document uploaded and processed successfully",
  "document_id": "uuid-string",
  "chunks": 15,
  "filename": "example.pdf"
}
```

#### `POST /query`
Query the RAG system.

**Request Body:**
```json
{
  "query": "What is this document about?",
  "top_k": 5
}
```

**Response:**
```json
{
  "answer": "The document discusses...",
  "sources": [
    {
      "source": "example.pdf",
      "chunk_index": 3,
      "text_preview": "This section covers...",
      "relevance_score": 0.95
    }
  ],
  "query": "What is this document about?"
}
```

#### `GET /documents`
List all uploaded documents.

**Response:**
```json
{
  "documents": [
    {
      "id": "uuid-string",
      "filename": "example.pdf",
      "chunk_count": 15,
      "uploaded_at": "timestamp"
    }
  ]
}
```

#### `DELETE /documents/{document_id}`
Delete a document and all its chunks.

**Response:**
```json
{
  "message": "Document deleted successfully"
}
```

### Interactive API Documentation

Visit `http://localhost:8000/docs` for interactive Swagger UI documentation where you can test all endpoints.

## 📁 Project Structure

```
RAG APP/
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Environment variables (create this)
│   ├── chroma_db/             # Vector database storage (auto-created)
│   └── services/
│       ├── document_processor.py    # Document processing logic
│       ├── vector_store.py          # Vector database operations
│       └── rag_service.py           # RAG pipeline implementation
│
├── frontend/
│   ├── public/                # Static assets
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatInterface.tsx      # Main chat UI
│   │   │   ├── DocumentUpload.tsx     # File upload component
│   │   │   └── DocumentList.tsx       # Document management
│   │   ├── App.tsx            # Main application component
│   │   ├── main.tsx           # React entry point
│   │   └── index.css          # Global styles
│   ├── index.html             # HTML template
│   ├── package.json           # Node.js dependencies
│   ├── tsconfig.json          # TypeScript configuration
│   └── vite.config.ts         # Vite configuration
│
└── README.md                  # This file
```

## 🧠 How RAG Works

RAG (Retrieval-Augmented Generation) combines information retrieval with language generation:

### 1. **Document Ingestion**
- Documents are uploaded and processed
- Text is extracted based on file type (PDF, DOCX, TXT, MD)
- Text is split into smaller, manageable chunks

### 2. **Embedding Generation**
- Each text chunk is converted to a vector embedding using Sentence Transformers
- Embeddings capture semantic meaning in a numerical format
- Embeddings are stored in ChromaDB for efficient similarity search

### 3. **Query Processing**
- User's question is converted to an embedding
- Similarity search finds the most relevant document chunks (top-k)
- Retrieved chunks are ranked by relevance

### 4. **Context Formation**
- Relevant chunks are combined into a context
- Context includes source information (document name, chunk index)

### 5. **Answer Generation**
- Context and question are sent to the LLM (GPT-3.5-turbo)
- LLM generates an answer based on the provided context
- Response includes the answer and source citations

### Benefits of RAG:
- ✅ **Grounding**: Answers are based on actual documents, reducing hallucinations
- ✅ **Transparency**: Sources are cited, allowing fact-checking
- ✅ **Efficiency**: Only relevant information is used for generation
- ✅ **Flexibility**: Easy to update knowledge by adding new documents

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `ModuleNotFoundError` when running the server
- **Solution**: Ensure you've installed all dependencies: `pip install -r requirements.txt`

**Problem**: `OPENAI_API_KEY not found` warning
- **Solution**: This is not an error. The app works without it, but answers will be less sophisticated. Add your API key to `backend/.env`

**Problem**: Port 8000 already in use
- **Solution**: Change the port in `main.py` or kill the process using port 8000

### Frontend Issues

**Problem**: Cannot connect to backend
- **Solution**: Ensure the backend server is running on `http://localhost:8000`

**Problem**: CORS errors
- **Solution**: The backend CORS is configured for `localhost:3000` and `localhost:5173`. If using a different port, update `backend/main.py`

### ChromaDB Issues

**Problem**: ChromaDB errors or corrupted data
- **Solution**: Delete the `backend/chroma_db` directory and restart the server (this will delete all stored documents)

### Document Processing Issues

**Problem**: PDF extraction returns empty text
- **Solution**: Some PDFs may be image-based or encrypted. Try a different PDF or convert to text first

**Problem**: Large documents cause memory issues
- **Solution**: Reduce `chunk_size` in `document_processor.py` or process smaller documents

## 🔧 Development

### Running in Development Mode

Backend with auto-reload:
```bash
cd backend
uvicorn main:app --reload
```

Frontend with hot module replacement:
```bash
cd frontend
npm run dev
```

### Building for Production

Frontend build:
```bash
cd frontend
npm run build
```

The built files will be in `frontend/dist/`. You can serve them using any static file server.

### Testing

Test the API endpoints using:
- Swagger UI: `http://localhost:8000/docs`
- Postman or any HTTP client
- The frontend interface

## 🚀 Future Enhancements

Potential improvements:
- [ ] Support for more document formats (images, HTML, etc.)
- [ ] User authentication and document permissions
- [ ] Conversation history and chat sessions
- [ ] Advanced chunking strategies (semantic, hierarchical)
- [ ] Multiple embedding models and comparison
- [ ] Export chat conversations
- [ ] Batch document upload
- [ ] Advanced search filters
- [ ] Docker containerization
- [ ] Production deployment guides

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues, questions, or contributions, please open an issue on the repository.

---

**Built with ❤️ using FastAPI, React, and ChromaDB**

