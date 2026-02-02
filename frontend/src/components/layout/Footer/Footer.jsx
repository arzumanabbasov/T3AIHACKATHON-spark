import { Link } from 'react-router-dom'
import './footer.css'

const Footer = () => {
  return (
    <footer>
        <div className='footer-content'>
            <div className='footer-col footer-col-1'>
                <h2 className='footer-heading'>Her Öğrenciye, Yolun Her Adımında Güç Veriyoruz.</h2>
                <p>
                    Yapay zeka ve yenilikçi teknolojilerle, öğrenme engellerini ortadan kaldırıyoruz. 
                    Özel ihtiyaçlara göre özelleştirilmiş eğitim içerikleri, renk körlüğüne uygun tasarımlar ve laboratuvar erişimi olmayanlar için 3D sanal laboratuvarlar sunarak, eğitimi herkes için erişilebilir hale getiriyoruz.
                </p>
            </div>
            <div className='footer-col footer-col-2'>
                <h2 className='footer-heading'>Site Haritası</h2>
                <ul className='footer-ul'>
                    <li>
                        <Link to='/' >Ana Sayfa</Link>
                    </li>
                    <li>
                        <Link to='/subjects' >Konular</Link>
                    </li>
                    <li>
                        <Link to='/experiments' >Laboratuvar</Link>
                    </li>
                    <li>
                        <Link to='/dashboard' >Panel</Link>
                    </li>
                </ul>
            </div>
            <div className='footer-col footer-col-3'>
                <h2 className='footer-heading'>İletişim</h2>
                <div>
                    <p>
                        Mail:
                        <Link to='mailto:info@spark.az' className='mail-phone'>info@spark.az</Link>
                    </p>
                    <p>
                        Telefon:
                        <Link to='tel:+994551234524' className='mail-phone'>+994 55 123 45 24</Link>
                    </p>
                </div>
                <div className='footer-social'>
                    <Link to=''>
                        <i className='fa-brands fa-instagram'></i>
                    </Link>
                    <Link to=''>
                        <i className='fa-brands fa-youtube'></i>
                    </Link>
                    <Link to=''>
                        <i className='fa-brands fa-x-twitter'></i>
                    </Link>
                    <Link to=''>
                        <i className='fa-brands fa-whatsapp'></i>
                    </Link>
                </div>
            </div>
        </div>
    </footer>
  )
}

export default Footer