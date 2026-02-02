# Spark AI

Özel gereksinimli bireyler için geliştirilmiş LMS platformumuz, disleksi, ADHD, renk körlüğü ve laboratuvar erişimi olmayanlar için kişiselleştirilmiş çözümler sunar. Kısa videolar, uyarlanmış materyaller ve 3D sanal laboratuvarlar ile her öğrencinin eşit ve verimli bir şekilde öğrenmesini sağlar.

## Spark: 563736
- Zaman Kazimov
- Ali Hasanli
- Arzuman Abbasov
- Isa Guliyev

## Uygulamadan Ekran Görüntüleri
![page1](https://github.com/user-attachments/assets/4888bdf9-6974-4138-a861-7c9cff5eeb3a)
![page5](https://github.com/user-attachments/assets/372ef5a8-6211-4c9a-bc61-f2c97d3745e1)
![download (5)](https://github.com/user-attachments/assets/5d52b201-b696-49d1-820b-32d45b6ea5a1)
![download (6)](https://github.com/user-attachments/assets/ae62a85c-754d-4806-b2b2-3c208555a722)


### Video link
[![Video Title](https://img.youtube.com/vi/q4PgZa8sQoA/0.jpg)](https://youtu.be/q4PgZa8sQoA)


## Uygulamayı Lokalde Çalıştırma

### IMPORTANT ⛔️⛔️⛔️⛔️

Do not forget to read last section of documentation. We added important note for you.


⛔️ there is a problem when you run with docker. it is not recognize `ffmpeg`. Please run normally first.

## Run normally

First you have to install `postgres`, `redis`, `ffmpeg`, `imagemagick` to your system. You can use brew. This will be the best case.

### First run backend:

```bash
cd backend
python -m venv env
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Second run frontend

```bash
cd frontend
npm i
npm run dev
```

## Run with Docker

### How to Run the Project

1. Clone the Repository: Ensure that you have cloned the project repository to your local machine. ([GitHub Link](https://github.com/kazimovzaman2/teknofest-spark))

2. Configure Environment Variables:
    - Locate the in the `.envs/` folder. There are 3 folders, `backend/` , `frontend/` , `postgres/` . And inside of them you can see `.env.example` files. This is the example of how to configure environment varaible.
    - ⚠️⚠️⚠️ It’s recommended to use same configuration (just copy, paste, and change its name). But, in `.envs/backend/.env` you need to create `OPENAI_API_KEY` ([Go to create](https://platform.openai.com/api-keys)), `ELEVEN_API_KEY` ([Go to create](https://elevenlabs.io/app/sound-effects/generate)) keys.

1. Build and Start the Containers:
    - Navigate to the root directory of the project where the `docker-compose.yml` file is located.
    - Run the following command to build and start the Docker containers:
    `docker-compose up --build` or
    `docker compose up —build`

And that’s it. You created our project.

- Backend - `http://localhost:8000`
    - Swagger schema: `http://localhost:8000/api/schema/swagger-ui/`
    - Admin dashboard: `http://localhost:8000/admin/`
    - Username: admin
    - Password: admin
- Frontend - `http://localhost:5173`

## See how frontend work

We make the video that shows how our application work. Also as you can see in the last part of video there is teacher form. For accessing this form, you can navigate this url `http://localhost/teacher`

## How backend work ⛔️⛔️⛔️

This is important. As i sad before, you can upload video, but in backend to generate video we use celery workers. And it take time to generate it (about 5 minute). After uploading document please wait a bit, and you can see backend logs to watch generation of video. If you see nothing realted with video in panel page, this means the process is continue. 

Also we store logs in `django.json` file. Example report in below.

```json
[
    {
        "interaction_id": 67297,
        "user_id": "17b52548-96fa-4531-9e35-72f1d957244e",
        "post_id": 18,
        "timestamp": "2024-09-06 15:36:45",
        "rating": "dislike",
        "feedback": "content",
        "feedback_text": "Video, ve seslendirme guzel, ancak konu cok basit",
        "session_duration": "7 san",
        "is_mobile": false,
        "browser": "Chromium"
    }
]
```
