# pawa_app

# 🚀 PAWA FastAPI App

PAWA is your backend companion for travel services, AI advice, user management, and file handling—all in one FastAPI app!  

---

## 🛠 Quick Start

Follow these steps and you'll have PAWA running in minutes.

### 1. Clone the repo

```bash
git clone [https://github.com/muvisi/pawa_app.git](https://github.com/muvisi/pawa_app.git)
cd pawa_app

# set up virtual environment
python3 -m venv venv
# Activate the virtual env
source venv/bin/activate

# install dependencies
pip install -r requirements.txt

# Database + env file
DB_NAME=pawa_db
DB_USER=postgres
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432

# JWT
JWT_SECRET_KEY=supersecretkey
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Redis (optional)
REDIS_URL=redis://127.0.0.1:6379/0

# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key

# Email via Postmark-Digital ocean is disabled by default.
POSTMARK_SERVER_TOKEN=your_postmark_token
DEFAULT_FROM_EMAIL=info@herilinktech.com

# Frontend URL
FRONTEND_URL=http://localhost:3000

# Run the app
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000