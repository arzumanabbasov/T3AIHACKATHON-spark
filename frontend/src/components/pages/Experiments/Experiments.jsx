import { Link } from "react-router-dom"
import ExperimentsDetail from "../ExperimentsDetail/ExperimentsDetail"
import expData from '../../../data/expData.json'
import './experiments.css'

const Experiments = ({setExpId}) => {
  const handleDivClick = (elem) => {
    setExpId(elem.id)
  }
  
  return (
    <div className="exp-container">
      <h1 className="exp-heading">Laboratuvar Deneyleri</h1>
      <div className="exp-row">
        <div className="exp-divs">
          {
            expData.map((elem, i) => (
              <Link to={`/experiment`} element={<ExperimentsDetail />}className="exp-div" key={i} onClick={() => handleDivClick(elem)}>  
                <img src={elem.imageLink} alt="" className="exp-img" />
                <div className="exp-swipe">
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

export default Experiments