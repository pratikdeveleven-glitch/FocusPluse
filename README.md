# FocusPulse Study Companion v2.1

FocusPulse is a React + Tailwind frontend with a FastAPI + SQLite backend.

## Windows setup

### 1. Backend
Open Command Prompt in the `backend` folder:

```bat
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
set OTP_MODE=sandbox
uvicorn app.main:app --reload
```

Backend: http://127.0.0.1:8000  
API docs: http://127.0.0.1:8000/docs

### 2. Frontend
Open a second Command Prompt in the `frontend` folder:

```bat
npm install
npm run dev
```

Frontend: http://localhost:5173

## Login and signup

- The first screen has separate **Login** and **Create account** tabs.
- Login: enter the email address or mobile number already registered.
- Create account: enter full name and email/mobile. Referral code is optional.
- Both flows verify with a six-digit sandbox OTP.
- In sandbox mode, the OTP is displayed directly on the verification screen. It is **not** sent to email or SMS because no delivery provider is configured.
- OTPs expire after five minutes.
- Existing accounts must use Login; new accounts must use Create account.

To send real OTPs, integrate an email/SMS provider and replace the sandbox delivery implementation before public deployment. Never expose sandbox OTPs in production.

## Timezone fix

The backend uses a fixed UTC+05:30 IST timezone offset. This avoids `ZoneInfoNotFoundError` on Windows installations that do not have an IANA timezone database. `tzdata` is also included as a Windows dependency for other timezone-aware Python libraries.

## Notes

- SQLite database file is created automatically at backend startup (`focuspulse_v3.db`).
- Do not delete the database if you want to keep your local accounts and study records.
- Change `FOCUSPULSE_SECRET` to a long random secret before deployment.
- Use HTTPS and a real OTP delivery provider before making the app public.
- Sandbox mode is for local development only.
