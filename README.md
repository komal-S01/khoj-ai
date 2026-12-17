<div align="center">

# 🔍 Khoj AI

**Reuniting Families. Restoring Hope.**

An AI system for finding missing persons using deep-learning face recognition, age progression and intelligent automation.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![Tailwind](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=flat&logo=tailwind-css&logoColor=white)
![InsightFace](https://img.shields.io/badge/InsightFace-face%20AI-blue?style=flat)

</div>

## 📖 Overview

Khoj AI helps authorities, NGOs and communities find missing persons. It combines face recognition, age progression, social-handle checks and an AI chatbot in one web app.

## ✨ Features

| Feature | Description |
|---|---|
| 🎯 Live face detection & recognition | Detect and identify faces from a webcam or uploaded image using InsightFace (antelopev2). |
| 👁️ Liveness (blink) check | Eye-openness ratio from 106-point landmarks on webcam frames. |
| 👴 Age progression | Before/after visualisations of how a person may look when older. |
| 🔎 Social handle checker | Checks whether a username exists on Twitter, Instagram and GitHub. |
| 🤖 Chatbot | Embedded assistant that answers questions about the app. |
| 📊 Dashboard | Charts of missing-person statistics. |

## 🧠 Project structure

```
.
├── app/                    → Backend: FastAPI + InsightFace
│   ├── main.py             → API entry point (/health, /social-check)
│   ├── api/face_routes.py  → /face/search
│   ├── gallery/            → Known faces + precomputed embeddings
│   ├── generate_metadata.py→ Rebuilds embeddings from gallery photos
│   └── requirements.txt
├── khoj-light-path/        → Frontend: React + Vite + TypeScript + Tailwind
├── Dockerfile              → Backend container (Hugging Face Spaces / Render / Railway)
└── README.md
```

## 🚀 Run locally

**Prerequisites:** Python 3.10, Node.js 18+, Git.

### Backend (http://localhost:8000)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r app/requirements.txt
uvicorn app.main:app --reload        # run from the repository root
```

On first start the InsightFace `buffalo_s` model (~120 MB) is downloaded automatically into `app/ml/models/`. Set `FACE_MODEL=buffalo_l` or `antelopev2` for higher accuracy on a bigger server, then re-run `generate_metadata.py`.

To rebuild the gallery embeddings after adding photos to `app/gallery/<Person Name>/`:

```bash
python app/generate_metadata.py
```

### Frontend (http://localhost:8080)

```bash
cd khoj-light-path
npm install
cp .env.example .env     # set VITE_API_URL to your backend URL
npm run dev
```

## ☁️ Deployment

- **Frontend → Vercel**: import the repo, set *Root Directory* to `khoj-light-path`, add env var `VITE_API_URL` = your backend URL.
- **Backend → Render (free)**: Render dashboard → *New* → *Blueprint* → pick this repo. `render.yaml` sets everything up. Any `*.vercel.app` site is allowed by CORS; add other domains to `ALLOWED_ORIGINS`. A `Dockerfile` is also included for Docker hosts.

The backend cannot run on Vercel: the face models are too large for serverless functions.

## 🔮 Future improvements

- Workflow automation (e.g. n8n) for model orchestration
- Multi-language support and accessibility
- Deepfake and spoof detection
- Larger datasets and law-enforcement database integration

## 🤝 Contributing

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit: `git commit -m "Add: your feature"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

## 📄 License

MIT License.

## 🙏 Acknowledgements

| Contributor | Role |
|---|---|
| InsightFace | Face AI models |
| Kaggle Face Recognition Dataset | Training & validation data |
| Shweta Ma'am & Rishit Sir | Trainers and mentors at Skillify Me |
| Perplexity AI | Research assistance |

## 📬 Contact

📧 imshubham1404@gmail.com

<div align="center">

Made with ❤️ to bring families back together · ⭐ Star this repo if you find it helpful!

</div>
