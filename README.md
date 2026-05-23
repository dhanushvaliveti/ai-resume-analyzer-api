# AI Resume Analyzer API

A Django REST Framework based backend project that allows users to upload resumes, extract PDF text, analyze skills, and generate weighted resume scores.

## Features

- User Registration
- User Login
- Token Authentication
- Resume Upload
- PDF Text Extraction
- Skill Extraction
- Weighted Scoring System
- Resume Analysis API
- Resume Delete API

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- PyPDF2

## Project Structure

core/
│
├── api/
├── utils/
│   ├── parser.py
│   ├── analyzer.py
│   └── skills.py
│
├── models.py
├── serializers.py
├── views.py

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /core/register/ | Register user |
| POST | /core/login/ | Login user |
| POST | /core/upload/ | Upload resume |
| GET | /core/list/ | List resumes |
| GET | /core/<id>/ | Resume details |
| DELETE | /core/<id>/ | Delete resume |
| GET | /core/analyze/<id>/ | Analyze resume |

## Installation

```bash
git clone <repo-link>

cd resume_analyzer

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver




---

# 🔥 SAMPLE ANALYSIS RESPONSE

```md
## Sample Response

```json
{
    "skills": {
        "backend": [
            "python",
            "django"
        ]
    },
    "score": 60,
    "summary": "Moderate profile"
}


---

# 🔥 FUTURE IMPROVEMENTS

```md
## Future Improvements

- Job-description-based scoring
- NLP-based skill extraction
- Resume ranking
- Frontend dashboard