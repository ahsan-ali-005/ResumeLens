# ResumeLens — AI-Powered Resume Analyzer

ResumeLens is an AI-powered resume analysis platform that helps job seekers improve their resumes by evaluating them against a target job role and job description.

Users can upload their resumes in PDF format, receive AI-generated feedback, identify areas for improvement, and track their review history through a simple dashboard.

The platform uses **Google Gemini** to analyze resume content and provide structured feedback across important resume sections.

---

## Live Demo

- **Application:** [ResumeLens](https://resumelens-55834.streamlit.app/)

---

## Why I Built This

This is a **learning project**. I built it to practise:

- **FastAPI** fundamentals, including routing, dependency injection, asynchronous database access, JWT authentication, and background processing.
- **LangChain** fundamentals, including prompt templates, structured output, and chains.
- Bringing different technologies together to build a real-world application, including task queues, cloud storage, transactional emails, database migrations, and deployment.

It is not intended to be a production-grade SaaS, but I tried to follow production practices wherever possible.

---

## Features

### Authentication & Account Management
- User registration and login.
- Email verification.
- JWT-based authentication.
- Forgot password and password reset functionality.
- Change password.
- Logout functionality.

### Resume Management
- Upload resumes in PDF format.
- Secure resume storage using Supabase Storage.
- View uploaded resumes.
- Delete resumes.
- File validation and upload restrictions.

### AI-Powered Resume Analysis
- Analyze resumes using Google Gemini.
- Evaluate resumes against a target job role and job description.
- Generate structured feedback for six resume sections:
  - Contact Information
  - Professional Summary
  - Skills
  - Work Experience
  - Education
  - Projects
- Identify strengths and areas that need improvement.
- Receive actionable suggestions to improve resume quality.

### Review Management
- Background processing using Celery.
- Track review processing status.
- View previous reviews.
- Access detailed feedback for individual reviews.
- Maintain multiple reviews for a resume.

### Dashboard
- Personalized dashboard.
- Resume overview.
- Review history.
- Detailed review results.

---

## Application Architecture

ResumeLens follows a modular architecture with separate frontend and backend applications.

```text
                 User
                  |
                  v
          Streamlit Frontend
                  |
                  v
             FastAPI Backend
                  |
       +----------+----------+
       |          |          |
       v          v          v
  PostgreSQL  Supabase    Redis
  Database    Storage       |
                            |
                            v
                       Celery Worker
                            |
                            v
                      Google Gemini
                            |
                            v
                     Review Results
                            |
                            v
                      PostgreSQL
```

**Email Services:** Brevo API is used for email verification and password reset emails.

---

## Tech Stack

### Frontend
- Python
- Streamlit
- Requests

### Backend
- Python
- FastAPI
- Pydantic
- SQLModel
- SQLAlchemy
- Alembic
- JWT Authentication

### AI & Background Processing
- Google Gemini API
- LangChain
- Celery
- Redis

### Database & Storage
- PostgreSQL
- Supabase
- Supabase Storage

### Email & Integrations
- Brevo API

### Deployment & Hosting
- SnapDeploy — Backend hosting (free tier)
- Streamlit Community Cloud — Frontend hosting (free tier)
- Supabase — PostgreSQL database and file storage (free tier)
- Upstash Redis — Redis service (free tier)

---

## Project Structure

```text
ResumeLens/
│
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── redis.py
│   │   └── celery.py
│   │
│   ├── models/
│   │   └── models.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── resumes.py
│   │   └── review.py
│   │
│   ├── schemas/
│   │
│   ├── services/
│   │   ├── email.py
│   │   ├── llm.py
│   │   └── ...
│   │
│   ├── tasks/
│   │   └── email_tasks.py
│   │
│   ├── templates/
│   │   └── emails/
│   │
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── pages/
│   ├── services/
│   ├── app.py
│   └── requirements.txt
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── alembic.ini
├── .gitignore
└── README.md
```

*Note: This is a high-level project structure. Some files and directories may be omitted for readability.*

---

## Getting Started

Follow these instructions to run ResumeLens locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ahsan-ali-005/ResumeLens.git
cd ResumeLens
```

### 2. Backend Setup

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r app/requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root.

Add the following variables:

```env
DATABASE_URL=your_postgresql_connection_string

SECRET_KEY=your_secure_secret_key
ALGORITHM=HS256

REDIS_URL=your_redis_connection_url

CELERY_BROKER=your_redis_broker_url
CELERY_BACKEND=your_redis_backend_url

MAIL_FROM=your_verified_sender_email
BREVO_API_KEY=your_brevo_api_key

DOMAIN_URL=http://127.0.0.1:8000
FRONTEND_URL=http://localhost:8501

ALLOWED_ORIGINS=["http://localhost:8501"]

GOOGLE_API_KEY=your_google_gemini_api_key
LLM_MODEL=your_configured_gemini_model

SUPABASE_URL=your_supabase_project_url
SUPABASE_SECRET_KEY=your_supabase_secret_key
```

**Important:**
- Replace all placeholder values with your own credentials.
- Never commit your `.env` file to GitHub.
- Keep your API keys, database credentials, and secret keys private.
- Use production URLs and environment variables when deploying.

### 4. Database Migrations

Run database migrations from the project root:

```bash
alembic upgrade head
```

This creates or updates the database schema using Alembic migrations.

### 5. Start the Backend

From the project root:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

### 6. Start the Celery Worker

Open another terminal, activate the same backend virtual environment, and run:

```bash
celery -A app.core.celery worker --pool=solo --loglevel=info
```

The worker handles background tasks such as resume review processing and email delivery.

### 7. Frontend Setup

Open another terminal and navigate to the project root.

Create a separate virtual environment:

```powershell
python -m venv frontend-venv
.\frontend-venv\Scripts\Activate.ps1
```

Install frontend dependencies:

```bash
pip install -r frontend/requirements.txt
```

Start Streamlit:

```bash
streamlit run frontend/app.py
```

The frontend will be available at:

```text
http://localhost:8501
```

---

## How It Works

1. **Create an Account:** Register and verify your email address.
2. **Login:** Sign in securely to access your dashboard.
3. **Upload Resume:** Upload your resume in PDF format.
4. **Provide Job Details:** Enter your target job role and job description.
5. **Start Analysis:** Request an AI-powered resume review.
6. **Background Processing:** Celery processes the review asynchronously.
7. **AI Evaluation:** Google Gemini evaluates the resume against the provided job details.
8. **View Results:** Explore structured feedback and improvement suggestions.
9. **Track Progress:** Access previous reviews from your dashboard.

---

## Resume Review Categories

ResumeLens evaluates six important sections:

| Section | What It Evaluates |
|---|---|
| Contact Information | Completeness and presentation of contact details |
| Professional Summary | Relevance and clarity of the professional summary |
| Skills | Relevant technical and professional skills |
| Experience | Work experience, responsibilities, and achievements |
| Education | Academic qualifications and details |
| Projects | Project descriptions, technologies, and contributions |

---

## Security & Data Handling

ResumeLens includes several security measures:

- JWT-based authentication.
- Password hashing using bcrypt.
- Email verification.
- Password reset functionality.
- Protected API endpoints.
- Private Supabase Storage bucket for resumes.
- Signed URLs for temporary file access.
- Resume file validation.
- Configurable CORS origins.
- Environment-based secret management.

Uploaded resumes are stored in Supabase Storage rather than being treated as public files.

---

## Deployment Notes & Limitations

ResumeLens is deployed using free-tier hosting services.

Please keep the following limitations in mind:

- **Backend availability:** The free-tier backend hosting environment may stop or sleep when inactive. The application may take some additional time to respond when it becomes active again.
- **Frontend availability:** Streamlit Community Cloud may also experience temporary delays or availability limitations.
- **Free-tier resources:** Database, storage, Redis, and hosting services are subject to their respective free-tier usage limits.
- **Background processing:** Resume reviews depend on the availability of the Celery worker and Redis service.

These limitations are related to the free hosting environment and may affect application availability or response time.

---

## Contributing

Contributions, suggestions, and bug reports are welcome.

If you want to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test your changes.
5. Submit a pull request.

---

## Author

**Ahsan Ali**

BS Computer Science Student | AI Engineer

- GitHub: [ahsan-ali-005](https://github.com/ahsan-ali-005)
- Project: [ResumeLens](https://github.com/ahsan-ali-005/ResumeLens)

---

**Built with Python, FastAPI, Streamlit, and Google Gemini.**