# Password Strength Checker

## Project Description
Password Strength Checker is a web-based application developed using Python and Flask. It checks the strength of a user's password based on different security conditions and provides suggestions to improve password security.

The application has a simple and user-friendly interface where users can enter a password and check whether it is Weak, Medium, or Strong.

## Technologies Used
- **Python** – Backend programming
- **Flask** – Web framework
- **HTML** – Webpage structure
- **CSS** – Website styling
- **JavaScript** – Show/Hide password functionality
- **Regular Expressions (Regex)** – Password validation

## Features
- Checks password length.
- Checks for uppercase letters.
- Checks for lowercase letters.
- Checks for numeric digits.
- Checks for special characters.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions to improve password strength.
- Show/Hide password functionality.
- Simple and user-friendly interface.

## Password Strength Criteria

The application checks five conditions:

1. Password contains at least 8 characters.
2. Password contains at least one uppercase letter.
3. Password contains at least one lowercase letter.
4. Password contains at least one number.
5. Password contains at least one special character.

### Strength Classification
- **Weak:** Score of 0–2
- **Medium:** Score of 3–4
- **Strong:** Score of 5

## Project Structure

```text
Password-Strength-Checker/
│
├── app.py
├── password_checker.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sudh-an-shu/Password-Strength-Checker.git
```

### 2. Open the Project Folder

```bash
cd Project
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## How It Works

1. The user enters a password in the website.
2. The HTML form sends the password to the Flask application using a POST request.
3. Flask receives the submitted password.
4. The Python password-checking function evaluates the password using regular expressions.
5. The application calculates a score and determines the password strength.
6. The result and improvement suggestions are displayed on the webpage.

## Future Enhancements
- Common password detection.
- Password entropy calculation.
- Improved password security analysis.
- More interactive user interface.
- Additional security recommendations.

## Security Note
Passwords are processed temporarily for strength evaluation. The application does not intentionally store entered passwords. Do not enter real or sensitive passwords into an experimental deployment.

## Author
**Sudhanshu**

## License
This project is developed for educational purposes.#
