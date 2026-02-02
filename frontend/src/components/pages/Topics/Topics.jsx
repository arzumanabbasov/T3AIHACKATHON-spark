import { useParams, Link } from "react-router-dom"
import Detail from "./../Detail/Detail"
import data from '../../../data/data.json'
import './topics.css'

const Topics = ({setId}) => {
  const params = useParams()
  const sbj = params.subj

  const subject = data.find((elem) => elem.name == sbj)

  const handleDivClick = (elem) => {
    setId(elem.id)
  }
  
  return (
    <div className="tpc-container">
      <h1 className="tpc-heading">{subject.heading}</h1>
      <div className="tpc-row">
        <div className="tpc-divs">
          {
            subject.topics.map((elem, i) => (
              <Link to={`/detail`} element={<Detail />}className="tpc-div" key={i} onClick={() => handleDivClick(elem)}>  
                <img src={elem.imgLink} alt="" className="tpc-img" />
                <div className="swipe">
                  <h2>{elem.title}</h2>
                </div>
              </Link>
            ))
          }
        </div>
      </div>
    </div>
  )
}

export default Topics