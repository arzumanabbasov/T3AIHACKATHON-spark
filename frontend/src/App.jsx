import { BrowserRouter as Router, Routes, Route } from "react-router-dom"
import { useState } from "react"
import './style.css'
import data from './data/data.json'
import Navbar from "./components/layout/Navbar/Navbar"
import Footer from "./components/layout/Footer/Footer"
import Home from "./components/pages/Home/Home"
import Experiments from "./components/pages/Experiments/Experiments"
import Subjects from "./components/pages/Subjects/Subjects"
import Topics from "./components/pages/Topics/Topics"
import Detail from "./components/pages/Detail/Detail"
import ExperimentsDetail from "./components/pages/ExperimentsDetail/ExperimentsDetail"
import Dashboard from "./components/pages/Dashboard/Dashboard"
import Teacher from "./components/pages/Teacher/Teacher"

const App = () => {
  const [name, setName] = useState('')
  const [id, setId] = useState('')
  const [expId, setExpId] = useState('')

  return (
    <>
      <Router>
        <Navbar />
        <Routes>
          <Route path='/' element={<Home name={name} id={id} />} />
          <Route path='/experiments' element={<Experiments setExpId={setExpId} />} />
          <Route path='/experiment' element={<ExperimentsDetail expId={expId} />} />
          <Route path='/detail' element={<Detail data={data} name={name} id={id} />} />
          <Route path='/subjects' element={<Subjects setName={setName} />} />
          <Route path='/dashboard' element={<Dashboard />} />
          <Route path='/teacher' element={<Teacher />} />
          <Route path='/subjects' element={<Topics setId={setId} />} >
            <Route path=':subj' element={<Topics />}>
            </Route>
          </Route>
        </Routes>
        <Footer />  
      </Router>
    </>
  )
}

export default App
