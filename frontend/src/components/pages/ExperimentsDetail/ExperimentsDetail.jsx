import expData from '../../../data/expData.json'
import './experimentsDetail.css'

const ExperimentsDetail = ({expId}) => {
  const selectedExp = expData.find((elem) => elem.id === expId)

  return (
    <div className='edt-container'>
            <div className='edt-row'>
                <div className='edt-div'>
                    <div className='edt-content'>
                        <h2>{selectedExp.title}</h2>
                        <p>{selectedExp.text}</p>
                    </div>
                    <div className='edt-iframe' dangerouslySetInnerHTML={{ __html: selectedExp.frameLink }}></div>
                </div>
            </div>
        </div>
  )
}

export default ExperimentsDetail