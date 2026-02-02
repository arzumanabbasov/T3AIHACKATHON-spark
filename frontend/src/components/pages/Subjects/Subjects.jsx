import { Link } from 'react-router-dom'
import data from './../../../data/data.json' 
import './subjects.css'

const Subjects = ({name, setName}) => {
    const handleDivClick = (elem) => {
        setName(elem.name)
    }

      
    return (
        <div className="sbj-container">
            <h1 className='sbj-heading'>Konu Tabanlı Öğrenme</h1>
            <div className='sbj-row'>
                <div className='sbj-divs'>
                    {
                        data.map((elem, i) => (
                            <Link 
                                to={`/subjects/${elem.name}`} 
                                key={i} 
                                onClick={() => handleDivClick(elem)}
                                className='sbj-div'
                            >
                                <img src={elem.imgLink} alt={elem.title} className='sbj-img' />
                                <div className='overlay'>
                                    <div className='sbj-content'>
                                        <h2>{elem.title}</h2>
                                    </div>
                                </div> 
                            </Link>
                        ))
                    }
                </div>
            </div>
        </div>
    )
}

export default Subjects