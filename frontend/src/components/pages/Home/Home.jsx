import { Link } from 'react-router-dom'
import tick from '/assets/img/tick.svg'
import teknofest_logo from '/assets/img/teknofest-logo.png'
import row2icon1 from '/assets/img/row2icon1.png'
import row2icon2 from '/assets/img/row2icon2.png'
import row2icon3 from '/assets/img/row2icon3.png'
import row3icon1 from '/assets/img/row3icon1.png'
import row3icon2 from '/assets/img/row3icon2.png'
import row4icon1 from '/assets/img/row4icon1.png'
import row4icon2 from '/assets/img/row4icon2.png'
import row4icon3 from '/assets/img/row4icon3.png'
import row4icon4 from '/assets/img/row4icon4.png'
import row5icon1 from '/assets/img/row5icon1.png'
import row5icon2 from '/assets/img/row5icon2.png'
import row5icon3 from '/assets/img/row5icon3.png'
import './home.css'

const Home = () => {
    return (
        <div className='home-section'>
            <div className='home-row-1'>
                <div className='header-section'>
                    <div className='header-content'>
                        <h3>İnternet olan her yerde</h3>
                        <h1>
                            HER ÖĞRENCİYİ ODAK VE 
                            <p>KAPSAYICIYLA GÜÇLENDİRİN!</p>
                        </h1>
                        <div>
                            <Link to='/subjects' className='seemore-btn'>DAHA FAZLA!</Link>
                            <Link to='/subjects' className='download-btn'>ŞİMDİ DENE!</Link>
                        </div>
                        <p>5 kez ücretsiz kullanım</p>
                    </div>
                    <div className='header-background'>
                        <img src={teknofest_logo} alt="Header Background" />
                    </div>
                </div>
            </div>
            <div className='home-row-2'>
                <div className='row-2-text'>
                    <p className='title'>İçİnde neler var?</p>
                    <h2 className='subtitle'>Eğitimde Yeni Bir Dönem Başlatın!</h2>
                    <p className='explanation'>
                        Öğrencilerinizin ihtiyaçlarına uygun olarak özelleştirilmiş eğitim çözümleriyle tanışın. 
                        Öğrenmeyi daha ilgi çekici, erişilebilir ve etkili hale getirin!
                    </p>
                </div>
                <div className='row-2-boxes'>
                    <div id='box1'>
                        <img src={row2icon2} alt="tick" className='text-icon' />
                        <h4>Dinamik Görsel İçerikler</h4>
                        <p>
                            ADHD'li öğrenciler için hazırlanan kısa, dikkat çekici videolarla öğrenme sürecini hızlandırın ve odaklanmayı kolaylaştırın. 
                            Görseller, animasyonlar ve interaktif elementlerle zenginleştirilmiş öğrenme deneyimi sunun.
                        </p>
                    </div>
                    <div id='box2'>
                    <img src={row2icon1} alt="tick" className='text-icon' />
                        <h4>Renk Körlüğü Dostu Tasarım</h4>
                        <p>
                            Renk körlüğüne sahip bireyler için optimize edilmiş görseller ve renk seçenekleriyle, 
                            eğitimin her adımını daha okunabilir ve anlaşılır hale getirin. Eğitim materyallerini herkes için erişilebilir yapın.
                        </p>
                    </div>
                    <div id='box3'>
                        <img src={row2icon3} alt="tick" className='text-icon' />
                        <h4>3D Sanal Laboratuvar</h4>
                        <p>
                            Laboratuvarlara erişimi olmayan öğrenciler için geliştirilmiş 3D sanal laboratuvar deneyimi sunun. 
                            Deneyleri ve pratik çalışmaları ev konforunda gerçekleştirmelerini sağlayın.
                        </p>
                    </div>
                </div>
            </div>  
            <div className='home-row-3'> 
                <div className='features'>
                    <div className='features-img'>
                        <img src={row3icon1} alt="" />
                    </div>
                    <div className='feature'>
                        <h3>Verimli Öğrenme</h3>
                        <p>Öğrencilerinizin ihtiyaçlarına göre optimize edilmiş eğitim içerikleriyle daha verimli bir öğrenme deneyimi</p>
                        <ul>
                            <li>
                                <img src={tick} alt="tick" />
                                <p>Özelleştirilmiş Dersler</p>
                            </li>
                            <li>
                                <img src={tick} alt="tick" />
                                <p>Kolay Erişim</p>
                            </li>
                            <li>
                                <img src={tick} alt="tick" />
                                <p>Performans İzleme</p>
                            </li>
                        </ul>
                    </div>
                </div>
                <div className='features home-row3-reverse'>
                    <div className='features-img'>
                        <img src={row3icon2} alt="" />
                    </div>
                    <div className='feature'>
                        <h3>Etkileyici Deneyimler</h3>
                        <p>Öğrencilerinizin eğitim yolculuğunu görsel ve etkileşimli içeriklerle destekleyin.</p>
                        <ul>
                            <li>
                                <img src={tick} alt="tick" />
                                <p>Sanal Gerçeklik Laboratuvarları</p>
                            </li>
                            <li>
                                <img src={tick} alt="tick" />
                                <p>Zenginleştirilmiş Video İçerikleri</p>
                            </li>
                            <li>
                                <img src={tick} alt="tick" />
                                <p>Anında Geri Bildirim</p>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>
            <div className='home-row-4'>
                <p>SONUÇLARIMIZ</p>
                <h2>Gösterilmeye değer harika sonuçlarımız</h2>
                <div className='results'>
                    <div className='result'>
                        <img src={row4icon1} alt="logo" />
                        <h3>42%</h3>
                        <p>Öğrenme Verimliliği</p>
                    </div>
                    <div className='result'>
                        <img src={row4icon2} alt="logo" />
                        <h3>3 milyon</h3>
                        <p>Renk Körlüğü Destek</p>
                    </div>
                    <div className='result'>
                        <img src={row4icon3} alt="logo" />
                        <h3>38%</h3>
                        <p>Laboratuvar Erişimi</p>
                    </div>
                    <div className='result'>
                        <img src={row4icon4} alt="logo" />
                        <h3>54%</h3>
                        <p>Akademik Başarı</p>
                    </div>
                </div>
            </div>
            <div className='home-row-5'>
                <h2>Basit ve Uygun Fiyatlandırma.</h2>
                <p>Paketlerimiz her sunulan hizmetten bir adet üretim için fiyatlandırılmıştır.</p>
                <div className='price-cards'>
                    <div>
                        <h3>Görüntü</h3>
                        <p className='price-features'>ödedikçe kullan</p>
                        <img src={row5icon1} alt="" />
                        <p className='feature-price'>₺1.70</p>
                        <Link to='/subjects' className='seemore-btn'>SİPARİŞ ET!</Link>
                    </div>
                    <div>
                        <h3>Video</h3>
                        <p className='price-features'>ödedikçe kullan</p>
                        <img src={row5icon2} alt="" />
                        <p className='feature-price'>₺14.28</p>
                        <Link to='/subjects' className='seemore-btn'>SİPARİŞ ET!</Link>
                    </div>
                    <div>
                        <h3>Tam Erişim</h3>
                        <p className='price-features'>ödedikçe kullan</p>
                        <img src={row5icon3} alt="" />
                        <p className='feature-price'>₺13.60</p>
                        <Link to='/subjects' className='seemore-btn'>SİPARİŞ ET!</Link>
                    </div>
                </div>
            </div>
        </div>
    )
}

export default Home