import { useState, useRef, useEffect } from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import logo from '/assets/img/sparklogo.png'
import './navbar.css'

const Navbar = () => {
  const [isMenuOpen, setMenuOpen] = useState(false)

  const {pathname} = useLocation()
  const menuRef = useRef(null)

  const toggleMenu = () => {
    setMenuOpen(!isMenuOpen)
  }

  useEffect(() => {
    setMenuOpen(false) 
  }, [ pathname ])

  return (
    <header>
      <nav>
        <div>
          <NavLink to='/'>
            <img src={logo} alt='Logo' className='nav-logo' />
          </NavLink>
        </div>
        <div className={`nav-div ${isMenuOpen ? 'open' : ''}`} ref={menuRef}>
          <ul className='nav-ul'>
            <li>
              <NavLink to='/' activeclassname='active'>
                Ana Sayfa
              </NavLink>
            </li>
            <li>
              <NavLink to='/subjects' activeclassname='active'>
                Konular
              </NavLink>
            </li>
            <li>
              <NavLink to='/experiments' activeclassname='active'>
                Laboratuvar
              </NavLink>
            </li>
            <li>
              <NavLink to='/dashboard' activeclassname='active'>
                Panel
              </NavLink>
            </li>
          </ul>
        </div>
        <i className="fa-solid fa-bars hamburger-icon" onClick={toggleMenu}></i>
      </nav>
    </header>
  )
}

export default Navbar
