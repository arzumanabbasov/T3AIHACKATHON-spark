import './detail.css'

const Detail = ({data, name, id}) => {
    const selectedSubject = data.find((elem) => elem.name == name)
    const selectedDetail = selectedSubject.topics.find((elem) => elem.id == id)

    return (
        <div className='dt-container'>
            <div className='dt-row'>
                <div className='dt-div'>
                    <div className='dt-content'>
                        <h2>{selectedDetail.title}</h2>
                        <p>{selectedDetail.text}</p>
                    </div>
                    <div className='dt-iframe' dangerouslySetInnerHTML={{ __html: selectedDetail.frameLink }}></div>
                </div>
            </div>
        </div>
    )
}

export default Detail