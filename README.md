
# Login Attempt Control System

## Project Description
A Python-based login security system that protects user accounts against repeated incorrect password attempts.

## Features
- Password hashing using PBKDF2-HMAC SHA-256.
- Random salt for each password.
- Secure password comparison using hmac.compare_digest.
- Account lock after 3 incorrect attempts.
- Temporary lock duration of 5 minutes.
- Login attempt logging.
- Same error message for unknown usernames and incorrect passwords.
- Automatic failed-attempt counter reset after successful login.

## Technologies Used
- Python 3
- hashlib
- hmac
- os
- time
- datetime

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run:

```bash
python login_system.py
```

## Test Account

Username: student

Password: Student@123

## Test Results

1. Correct password - Login successful.
2. Three incorrect passwords - Account locked.
3. Correct password during lock - Login refused.
4. Unknown username - Generic error message.
5. Login after lock expires - Login successful.

## Security Rules
- Never store plain-text passwords.
- Use salted password hashing.
- Lock accounts after repeated failed attempts.
- Record login attempts in a log file.

## Author
Cybersecurity & Digital Forensics Student
