import './teacher.css'
import { useState, useRef } from 'react'

const Teacher = () => {
    const [title, setTitle] = useState('')
    const [groupNumber, setGroupNumber] = useState('')
    const [file, setFile] = useState(null)
    const [error, setError] = useState(null)
    const [dragOver, setDragOver] = useState(false)
    const [isOpen, setIsOpen] = useState(false)
    const [okay, setOkay] = useState(null)

    const fileInputRef = useRef(null)

    const options = ['654.21ES', '652.22E', '632.20A', '645.21AS']

    const handleOptionClick = (option) => {
        setGroupNumber(option)
        setIsOpen(false)
    }

    const handleTitleChange = (e) => {
        setTitle(e.target.value)
    }

    const handleGroupNumberChange = (e) => {
        setGroupNumber(e.target.value)
    }

    const handleDragOver = (e) => {
        e.preventDefault()
        setDragOver(true)
    }

    const handleDragEnter = (e) => {
        e.preventDefault()
        setDragOver(true)
    }

    const handleDragLeave = (e) => {
        e.preventDefault()
        setDragOver(false)
    }

    const handleDrop = (e) => {
        e.preventDefault()
        setDragOver(false)
        const droppedFile = e.dataTransfer.files[0]
        handleFileChange({ target: { files: [droppedFile] } })
    }

    const handleFileChange = (e) => {
        const selectedFile = e.target.files[0]
        const allowedTypes = ['application/pdf', 'image/jpeg', 'image/png']

        if (selectedFile && allowedTypes.includes(selectedFile.type)) {
            setFile(selectedFile)
            setError(null)
        } else {
            setFile(null)
            setError('Please select a valid file type (PDF, JPEG, or PNG)')
        }
    }

    const handleDropzoneClick = () => {
        fileInputRef.current.click()
    }

    const handleSubmit = async (e) => {
        e.preventDefault()
        if (!title || !groupNumber || !file) {
            setError('⚠ Please fill out all fields')
        }

        try {
            const reader = new FileReader()
            reader.onload = async () => {
                const formData = {
                    title: title,
                    group_number: groupNumber,
                    file: reader.result
                }

                try {
                    const response = await fetch(`${import.meta.env.VITE_API_URL}/api/teacher/form/`, {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify(formData)
                    })
                    if (!response.ok) { 
                        throw new Error('Network response was not ok')
                    }
                    console.log('Upload successful')
                    setOkay('Dosyalar başarıyla yüklendi')
                } catch (error) {
                    console.error('Error:', error.message)
                }
            }

            reader.readAsDataURL(file)
        } catch (error) {
            console.error('Error:', error.message)
        }
    }

    return (
        <div className='teacher-section'>
            <div className='teacher-form'>
                <h2 className='form-title'>DOSYA YÜKLE</h2>
                <form onSubmit={handleSubmit}>
                    <div className="form-input-div">
                        <label>Başlık</label>
                        <input type="text" value={title} onChange={handleTitleChange} placeholder="Artifical Intelligence Syllabus" />
                    </div>
                    <div className='form-input-div'>
                        <label>Grup</label>
                        <div className="dropdown">
                            <div
                                className="dropdown-header"
                                onClick={() => setIsOpen(!isOpen)}
                            >
                                {groupNumber || 'Grup numarası seç'}
                                <span className={`arrow ${isOpen ? 'open' : ''}`}>▼</span>
                            </div>
                            <div className={`dropdown-options ${isOpen ? 'open' : ''}`}>
                                {
                                    options.map((option) => (
                                        <div
                                            key={option}
                                            className="dropdown-option"
                                            onClick={() => handleOptionClick(option)}
                                        >
                                            {option}
                                        </div>
                                    ))
                                }
                            </div>
                        </div>
                    </div>
                    <div className='form-input-div'>
                        <label>Dosya</label>
                        <div
                            className={`dropzone ${dragOver ? 'drag-over' : ''}`}
                            onDragOver={handleDragOver}
                            onDragEnter={handleDragEnter}
                            onDragLeave={handleDragLeave}
                            onDrop={handleDrop}
                            onClick={handleDropzoneClick}
                        >
                            <p className='drag-drop-text'>sürükle bırak ve ya seçmek için tıkla</p>
                            <input
                                type="file"
                                ref={fileInputRef}
                                style={{ display: 'none' }}
                                onChange={handleFileChange}
                            />
                        </div>
                    </div>
                    {error && <div className="error">{error}</div>}
                    {file && <div className='selected-file'>Yüklenilmiş dosya: {file.name}</div>}
                    {okay && <div className="okay">{okay}</div>}
                    <button type="submit" className='submit-button'>Gönder</button>
                </form>
            </div>
        </div>
    )
}

export default Teacher
