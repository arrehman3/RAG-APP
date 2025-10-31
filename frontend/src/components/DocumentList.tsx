import { useState, useEffect } from 'react'
import { FileText, Trash2, RefreshCw } from 'lucide-react'
import axios from 'axios'
import './DocumentList.css'

interface Document {
  id: string
  filename: string
  chunk_count: number
  uploaded_at?: string
}

interface DocumentListProps {
  documents: Document[]
  onDelete: () => void
  onRefresh: () => void
}

const DocumentList = ({ documents, onDelete, onRefresh }: DocumentListProps) => {
  const [deleting, setDeleting] = useState<string | null>(null)

  const handleDelete = async (documentId: string) => {
    if (!confirm('Are you sure you want to delete this document?')) {
      return
    }

    setDeleting(documentId)
    try {
      await axios.delete(`http://localhost:8000/documents/${documentId}`)
      onDelete()
    } catch (error: any) {
      alert(error.response?.data?.detail || 'Failed to delete document')
    } finally {
      setDeleting(null)
    }
  }

  useEffect(() => {
    onRefresh()
  }, [])

  return (
    <div className="document-list">
      <div className="document-list-header">
        <h2>📚 Documents</h2>
        <button className="refresh-button" onClick={onRefresh} title="Refresh">
          <RefreshCw size={18} />
        </button>
      </div>

      {documents.length === 0 ? (
        <div className="empty-state">
          <FileText size={48} />
          <p>No documents uploaded yet</p>
          <p className="empty-hint">Upload a document to get started</p>
        </div>
      ) : (
        <div className="document-items">
          {documents.map((doc) => (
            <div key={doc.id} className="document-item">
              <div className="document-info">
                <FileText size={20} className="document-icon" />
                <div className="document-details">
                  <div className="document-name">{doc.filename}</div>
                  <div className="document-meta">
                    {doc.chunk_count} {doc.chunk_count === 1 ? 'chunk' : 'chunks'}
                  </div>
                </div>
              </div>
              <button
                className="delete-button"
                onClick={() => handleDelete(doc.id)}
                disabled={deleting === doc.id}
                title="Delete document"
              >
                {deleting === doc.id ? (
                  <div className="mini-spinner"></div>
                ) : (
                  <Trash2 size={16} />
                )}
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default DocumentList

