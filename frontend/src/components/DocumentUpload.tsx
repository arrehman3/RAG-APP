import { useState } from 'react'
import { Upload, File, CheckCircle, XCircle } from 'lucide-react'
import axios from 'axios'
import './DocumentUpload.css'

interface DocumentUploadProps {
  onUpload: () => void
}

const DocumentUpload = ({ onUpload }: DocumentUploadProps) => {
  const [dragActive, setDragActive] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [message, setMessage] = useState<{ type: 'success' | 'error', text: string } | null>(null)

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true)
    } else if (e.type === 'dragleave') {
      setDragActive(false)
    }
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(false)

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0])
    }
  }

  const handleFileInput = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0])
    }
  }

  const handleFile = async (file: File) => {
    const allowedTypes = ['.pdf', '.docx', '.doc', '.txt', '.md']
    const fileExt = '.' + file.name.split('.').pop()?.toLowerCase()

    if (!allowedTypes.includes(fileExt)) {
      setMessage({
        type: 'error',
        text: `File type ${fileExt} is not supported. Please upload PDF, DOCX, TXT, or MD files.`
      })
      setTimeout(() => setMessage(null), 5000)
      return
    }

    setUploading(true)
    setMessage(null)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await axios.post('http://localhost:8000/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })

      setMessage({
        type: 'success',
        text: `Document uploaded successfully! Processed ${response.data.chunks} chunks.`
      })

      onUpload()
      
      setTimeout(() => setMessage(null), 5000)
    } catch (error: any) {
      setMessage({
        type: 'error',
        text: error.response?.data?.detail || error.message || 'Failed to upload document'
      })
      setTimeout(() => setMessage(null), 5000)
    } finally {
      setUploading(false)
    }
  }

  return (
    <div className="document-upload">
      <h2>📄 Upload Documents</h2>
      
      <div
        className={`upload-area ${dragActive ? 'drag-active' : ''} ${uploading ? 'uploading' : ''}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <input
          type="file"
          id="file-input"
          className="file-input"
          onChange={handleFileInput}
          accept=".pdf,.docx,.doc,.txt,.md"
          disabled={uploading}
        />
        
        <label htmlFor="file-input" className="upload-label">
          {uploading ? (
            <>
              <div className="spinner"></div>
              <span>Uploading...</span>
            </>
          ) : (
            <>
              <Upload size={48} />
              <span>Drag & drop a file here</span>
              <span className="upload-hint">or click to browse</span>
              <span className="supported-formats">Supports: PDF, DOCX, TXT, MD</span>
            </>
          )}
        </label>
      </div>

      {message && (
        <div className={`upload-message ${message.type}`}>
          {message.type === 'success' ? (
            <CheckCircle size={20} />
          ) : (
            <XCircle size={20} />
          )}
          <span>{message.text}</span>
        </div>
      )}
    </div>
  )
}

export default DocumentUpload

