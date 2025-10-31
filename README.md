# 📘 Address Book API (FastAPI Assignment)

A simple and secure Address Book REST API built with **FastAPI**, **SQLModel**, and **JWT authentication**.

---

## 🛠️ Requirements

- Python **3.10+** (recommended)
- Git (optional)
- SQLite (default, no setup needed)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/rajesh80879/Address-book.git
cd Address-book

2️⃣ Create & Activate Virtual Environment
python -m venv env
# Linux / macOS
source env/bin/activate
# Windows (cmd)
env\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt


4️⃣ Configure Environment Variables
# .env
APP_NAME=Address Book API
DATABASE_URL=sqlite:///./address_book.db
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60


5️⃣ Run the Application

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

