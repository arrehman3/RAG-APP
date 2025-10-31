import { useState } from 'react'
import ChatInterface from './components/ChatInterface'
import DocumentUpload from './components/DocumentUpload'
import DocumentList from './components/DocumentList'
import './App.css'

function App() {
  const [documents, setDocuments] = useState<any[]>([])
  const [refreshKey, setRefreshKey] = useState(0)

  const handleDocumentUploaded = () => {
    setRefreshKey(prev => prev + 1)
    fetchDocuments()
  }

  const fetchDocuments = async () => {
    try {
      const response = await fetch('http://localhost:8000/documents')
      const data = await response.json()
      setDocuments(data.documents || [])
    } catch (error) {
      console.error('Error fetching documents:', error)
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>🤖 RAG Application</h1>
        <p>Retrieval-Augmented Generation with Document Q&A</p>
      </header>
      
      <div className="app-container">
        <div className="sidebar">
          <DocumentUpload onUpload={handleDocumentUploaded} />
          <DocumentList 
            key={refreshKey}
            documents={documents}
            onDelete={fetchDocuments}
            onRefresh={fetchDocuments}
          />
        </div>
        
        <div className="main-content">
          <ChatInterface />
        </div>
      </div>
    </div>
  )
}

export default App

