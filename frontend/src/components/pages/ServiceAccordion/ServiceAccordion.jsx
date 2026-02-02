import { useEffect, useState } from "react";
import { v4 as uuidv4 } from "uuid";
import style from "./ServiceAccordion.module.css";
import { Link } from "react-router-dom";

const ServiceAccordion = ({ serviceData }) => {
  const [clicked, setClicked] = useState(0);
  const [rate, setRate] = useState("");
  const [dislikeReason, setDislikeReason] = useState("");
  const [comment, setComment] = useState("");
  const [submittedData, setSubmittedData] = useState(null);
  const [startTime, setStartTime] = useState(0);
  const [isSubmitted, setIsSubmitted] = useState(false); // Başarı durumu için yeni state

  const handleToggle = (id) => {
    if (clicked === id) return setClicked(0);
    setClicked(id);
  };

  useEffect(() => {
    const now = new Date().getTime();
    setStartTime(now);
  }, []);

  const getDeviceInfo = () => {
    let brand = "Bilinmiyor";
    let isMobile = false;

    if (navigator.userAgentData) {
      brand = navigator.userAgentData.brands[0].brand;
      isMobile = navigator.userAgentData.mobile;
    } else {
      brand = navigator.userAgent.includes("Mobile") ? "Mobile" : "Desktop";
      isMobile = /Mobi|Android/i.test(navigator.userAgent);
    }

    return { brand, isMobile };
  };

  const handleSubmit = async (elemId) => {
    const deviceInfo = getDeviceInfo();
    const endTime = new Date().getTime();
    const timeSpent = Math.floor((endTime - startTime) / 1000);

    const data = {
      rating: rate,
      feedback_text: comment,
      feedback: rate === "dislike" ? dislikeReason : null,
      user_id: uuidv4(),
      browser: deviceInfo.brand,
      is_mobile: deviceInfo.isMobile,
      post_id: elemId,
      session_duration: timeSpent,
    };

    console.log(data);

    try {
      const response = await fetch(
        `${import.meta.env.VITE_API_URL}/api/teacher/user-feedback/`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(data),
        }
      );

      if (response.ok) {
        const result = await response.json();
        setSubmittedData(result);
        console.log("Başarıyla gönderildi:", result);
        setIsSubmitted(true);
      } else {
        console.error("Gönderim sırasında hata oluştu:", response.statusText);
      }
    } catch (error) {
      console.error("Hata:", error);
    }
  };

  return (
    <div className={style.section}>
      <ul className={style.accordion}>
        {serviceData &&
          serviceData.results.map((elem) => (
            <li
              key={elem.id}
              className={`${style.item} ${
                clicked === elem.id ? style.active : ""
              }`}
            >
              <div className={style.top} onClick={() => handleToggle(elem.id)}>
                <h4>{elem.title}</h4>
                <i className={`fa-solid fa-angle-down ${style.icon}`}></i>
              </div>
              <div className={style.content_grid}>
                <div className={style.content}>
                  <ul>
                    <li>
                      <div className={style.original}>
                        <h3>Orijinal Belge:</h3>
                        <Link
                          target="_blank"
                          to={elem.file}
                          className={style.prod}
                        >
                          belge
                        </Link>
                      </div>
                      <div className={style.images}>
                        <h3>Fotoğraf:</h3>
                        {elem.extracted_images.map((img, i) => (
                          <span key={i}>
                            {i + 1}.
                            <Link
                              target="_blank"
                              to={img.image}
                              className={style.prod}
                            >
                              incele
                            </Link>
                          </span>
                        ))}
                      </div>
                      <div className={style.video}>
                        <h3>Video Anlatım:</h3>
                        <div className={style.video_scrolling}>
                          <video controls className={style.video_content}>
                            <source src={elem.video_file} type="video/mp4" />
                          </video>
                        </div>
                      </div>
                    </li>
                    <li>
                      <div className={style.feedback}>
                        <h3>Görüşünüzü belirtin:</h3>
                        <div className={style.feedback_btns}>
                          <button
                            onClick={() => setRate("like")}
                            className={style.like}
                          >
                            Beğendim
                          </button>
                          <button
                            onClick={() => setRate("dislike")}
                            className={style.dislike}
                          >
                            Beğenmedim
                          </button>
                        </div>

                        {rate === "dislike" && (
                          <div>
                            <h4>Beğenmediyseniz neden?</h4>
                            <select
                              value={dislikeReason}
                              onChange={(e) => setDislikeReason(e.target.value)}
                            >
                              <option value="foto">Fotoğraf sorunu</option>
                              <option value="content">İçerik sorunu</option>
                              <option value="audio">Video ses sorunu</option>
                              <option value="captions">Altyazı sorunu</option>
                              <option value="view">Video görüntü sorunu</option>
                              <option value="other">Diğer</option>
                            </select>
                          </div>
                        )}

                        <div>
                          <textarea
                            placeholder="Yorumlarınızı buraya yazın"
                            value={comment}
                            onChange={(e) => setComment(e.target.value)}
                          />
                        </div>

                        {/* Başarı mesajı */}
                        {isSubmitted && (
                          <p className={style.success}>Başarıyla gönderildi!</p>
                        )}

                        {/* Gönder Butonu */}
                        <button
                          onClick={() => handleSubmit(elem.id)}
                          className={style.send_btn}
                        >
                          Gönder
                        </button>
                      </div>
                    </li>
                  </ul>
                </div>
              </div>
            </li>
          ))}
      </ul>
    </div>
  );
};

export default ServiceAccordion;
