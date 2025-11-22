# SQLite Quiz App

This is a simple web-based quiz application built with Python, Flask, and SQLite. It allows users to register, log in, take a quiz, and view their results.

## Features

*   User registration and login
*   Password hashing for security
*   A multiple-choice quiz
*   Stores quiz results for each user
*   Users can view their past quiz results

## Project Structure

```
.
├── app.py              # Main Flask application
├── create_table.py     # Script to create database tables
├── database.db         # SQLite database file
├── quiz_data.py        # Contains quiz questions
├── requirements.txt    # Python dependencies
├── static/             # Static files (CSS, JavaScript)
│   ├── css/
│   └── script.js
└── templates/          # HTML templates
    ├── home.html
    ├── login.html
    ├── quiz.html
    ├── register.html
    └── result.html
```

## Getting Started

### Prerequisites

*   Python 3
*   pip

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/sqlite-quiz-app.git
    cd sqlite-quiz-app
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create the database tables:**
    ```bash
    python create_table.py
    ```

5.  **Run the application:**
    ```bash
    python app.py
    ```

The application will be running at `http://127.0.0.1:5000`.

## How to Use

1.  Navigate to the home page.
2.  Register for a new account.
3.  Log in with your new credentials.
4.  Take the quiz.
5.  View your results.