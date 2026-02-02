import React, { useState, useEffect } from "react";
import { Gauge, gaugeClasses } from "@mui/x-charts/Gauge";
import "./dashboard.css";
import student from "/assets/img/student.png";
import ServiceAccardion from "./../ServiceAccordion/ServiceAccordion";
import lessons from "./../../../data/lessons.json";

const Dashboard = () => {
  const [selectedLesson, setSelectedLesson] = useState(null);
  const [serviceData, setServiceData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const settings = {
    width: 200,
    height: 200,
  };

  useEffect(() => {
    const fetchData = async () => {
      setLoading(true);
      setError(null);

      try {
        const response = await fetch(
          `${import.meta.env.VITE_API_URL}/api/teacher/`,
          {
            method: "GET",
            headers: {
              "ngrok-skip-browser-warning": "true",
            },
          }
        );
        if (!response.ok) {
          throw new Error("Network response was not ok");
        }
        const data = await response.json();
        setServiceData(data);
        console.log(data);
      } catch (error) {
        setError(error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  const handleLessonClick = (lesson) => {
    setSelectedLesson(lesson);
  };

  const handleBackClick = () => {
    setSelectedLesson(null);
  };

  return (
    <div className="dashboard-section">
      <div className="dashboard">
        <div className="dashboard-upper">
          <h3>AKADEMİK BİLGİLER</h3>
        </div>
        <div className="dashboard-info">
          <img src={student} alt="student" />
          <div className="text-info">
            <p>Ali Hasanli</p>
            <p>
              <span>Kayıt №:</span> A98DB973
            </p>
            <p>
              <span>Grup:</span> 654.21ES
            </p>
            <p>
              <span>Derece:</span> İlk Okul
            </p>
            <p>
              <span>Okul Müdürü:</span> Fatima Huseynova
            </p>
          </div>
        </div>
      </div>
      <div className="dashboard-lessons">
        {selectedLesson ? (
          <div className="lesson-details">
            <h2>{selectedLesson.name} Dökümanları:</h2>
            <ServiceAccardion serviceData={serviceData} />
            <button onClick={handleBackClick} className="back-button">
              Geri
            </button>
          </div>
        ) : (
          <div className="lessons">
            <h2>Dersler</h2>
            <div>
              {lessons.map((lesson, i) => (
                <div
                  key={i}
                  className="lesson"
                  onClick={() => handleLessonClick(lesson)}
                >
                  <div className="lesson-heading">
                    <i
                      className={`fa-solid ${lesson.icon}`}
                      style={{ color: lesson.color }}
                    ></i>
                    <h3>{lesson.name}</h3>
                  </div>
                  <p className="lesson-score">{lesson.correct}/25</p>
                  <Gauge
                    {...settings}
                    cornerRadius="50%"
                    value={lesson.value}
                    className="lesson-chart"
                    sx={(theme) => ({
                      [`& .${gaugeClasses.valueText}`]: {
                        fontSize: 40,
                      },
                      [`& .${gaugeClasses.valueArc}`]: {
                        fill: lesson.color,
                      },
                      [`& .${gaugeClasses.referenceArc}`]: {
                        fill: "#eeeded",
                      },
                    })}
                  />
                  <p className="lesson-last-date">{lesson.time} dakika önce</p>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default Dashboard;
