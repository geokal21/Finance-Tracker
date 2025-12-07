# Personal Finance Tracker 💰

A web-based personal finance tracker built with Flask, SQLite, and Chart.js. Track your income, expenses, and balance, with user authentication and interactive charts.

## Features

✅ User registration and login with secure password hashing (werkzeug.security)

✅ Add, view, and delete transactions (income/expense)

✅ Track total income, total expenses, and balance

✅ Interactive doughnut chart for visualizing finances

✅ Responsive design with modern UI

✅ Avatar generation for users

✅ Secure route protection with Flask-Login

## Demo
![alt text](img/ft1.png)
![alt text](img/ft2.png)


## Tech Stack

* Backend: Python 3.x, Flask, Flask-Login, Flask-SQLAlchemy
* Database: SQLite
* Frontend: HTML5, CSS3, JavaScript, Chart.js
* Security: Password hashing with werkzeug.security, session-based authentication

## Installation
1. Clone the repository
```bash
git clone https://github.com/yourusername/finance-tracker.git
cd finance-tracker
```

2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run the app
```bash
python app.py
```

5. Open in browser
```cpp
http://127.0.0.1:5000
```

## Usage
* Register a new account
* Login with your credentials
* Add transactions with date, category, amount, and type (income/expense)
* View totals and balance on the dashboard
* Delete transactions if needed
* Visualize your finances via the doughnut chart

## Project Structure
```csharp
finance-tracker/
│
├─ app.py                # Flask main app
├─ finance.db            # SQLite database
├─ requirements.txt      # Python dependencies
├─ templates/
│  ├─ index.html         # Main dashboard
│  ├─ login.html
│  └─ register.html
├─ static/
│  ├─ style.css          # Stylesheet
│  └─ script.js          # Chart rendering
└─ README.md
```

## Security & Best Practices
* Passwords are hashed before storing in the database
* User-specific transactions: users can only modify their own data
* Routes protected using @login_required
* Session management using Flask-Login with app.secret_key
* Frontend input validation (HTML5 required fields)
* Recommended: set DEBUG=False in production

## License 
This project is licensed under the MIT License.
