
import hashlib
import hmac
import os
import time
from datetime import datetime

# Login security settings
MAX_ATTEMPTS = 3
LOCK_TIME = 300  # 5 minutes
ITERATIONS = 600000

users = {}
failed_attempts = {}
locked_accounts = {}


# Create a salted password hash
def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        ITERATIONS
    )

    return salt, password_hash


# Register a user
def register_user(username, password):
    salt, password_hash = hash_password(password)

    users[username] = {
        "salt": salt,
        "password_hash": password_hash
    }

    print("User registered successfully!")


# Log login attempts
def log_attempt(username, status):
    with open("login_attempts.log", "a") as file:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(
            f"{current_time} | {username} | {status}\n"
        )


# Login function
def login(username, password):

    current_time = time.time()

    # Check account lock
    if username in locked_accounts:

        remaining = locked_accounts[username] - current_time

        if remaining > 0:
            print(f"Account temporarily locked. Try again in {int(remaining) + 1} seconds.")
            log_attempt(username, "FAILURE")
            return False

        else:
            del locked_accounts[username]
            failed_attempts[username] = 0

    # Check username and password
    user = users.get(username)

    if user is not None:
        salt = user["salt"]

        _, entered_hash = hash_password(password, salt)

        password_correct = hmac.compare_digest(
            entered_hash,
            user["password_hash"]
        )
    else:
        # Perform a dummy hash for unknown usernames
        dummy_salt = b"dummy_salt_12345"
        _, entered_hash = hash_password(password, dummy_salt)
        password_correct = False

    if password_correct:

        failed_attempts[username] = 0

        print("Login successful!")
        log_attempt(username, "SUCCESS")
        return True

    else:

        failed_attempts[username] = failed_attempts.get(username, 0) + 1

        attempts_left = MAX_ATTEMPTS - failed_attempts[username]

        if failed_attempts[username] >= MAX_ATTEMPTS:

            locked_accounts[username] = time.time() + LOCK_TIME

            print("Account locked for 5 minutes.")

        else:
            print(f"Invalid username or password. Attempts left: {attempts_left}")

        log_attempt(username, "FAILURE")
        return False


# Main program
def main():

    print("===== LOGIN ATTEMPT CONTROL SYSTEM =====")

    register_user("student", "Student@123")

    while True:

        print("\n1. Login")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            username = input("Username: ")
            password = input("Password: ")

            login(username, password)

        elif choice == "2":
            print("Exiting system...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
