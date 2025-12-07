from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from itsdangerous import URLSafeTimedSerializer, SignatureExpired, BadSignature
from datetime import datetime

app = Flask(__name__)
app.secret_key = "super_secret_key" 

# Serializer for tokens
serializer = URLSafeTimedSerializer(app.secret_key)
TOKEN_SALT = "password-reset-salt"
TOKEN_EXPIRATION_SECONDS = 3600

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User model
class User (db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(100), unique = True)
    password = db.Column(db.String(200))
    transactions = db.relationship('Transaction', backref='user', lazy=True)

# Database model (table)
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(50))
    category = db.Column(db.String(100))
    amount = db.Column(db.Float)
    type = db.Column(db.String(20))  # income / expense 
    user_id = db.Column(db.Integer, db.ForeignKey('user.id')) # New

# User loader
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))    

# Create database tables
with app.app_context():
    db.create_all()


# Register route
@app.route ('/register', methods = ['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return "Username already exist. Please choose another."

        new_user = User (username = username, password = password)
        db.session.add (new_user)
        db.session.commit()
        return redirect('/login')
    
    return render_template ('register.html')

# Auth routes (login / logout / register)
@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect('/')
        else:
            return "Incorrect data!"

    return render_template('login.html')

# Forgot password
@app.route('/forgot-password', methods = ['GET', 'POST'])
def forgot_passwords():
    if request.method == 'POST':
        username = request.form['username'].strip()
        user = User.query.filter_by(username = username).first()
        if not user:
            # For security, we don't reveal whether it exists or not — but for dev you can return a message
            return render_template('forgot_password.html', message = "If the user exists, instructions will be sent.")
        
        # We create a token that encrypts the username
        token = serializer.dumps (user.username, salt = TOKEN_SALT)
        reset_url = url_for ('reset_password', token = token, _external = True)

        print(f"[PASSWORD RESET] Send this link to the user: {reset_url}")

        return render_template ('forgot_password.html', message = "If the user exists, instructions were sent (check console in dev).")
    
    return render_template ('forgot_password.html')

@app.route('/reset-password/<token>', methods = ['GET', 'POST'])
def reset_password(token):
    try:
        username = serializer.loads(token, salt = TOKEN_SALT, max_age = TOKEN_EXPIRATION_SECONDS)
    except SignatureExpired:
        return "The token has expired.", 400
    except BadSignature:
        return "Invalid token.", 400

    user = User.query.filter_by(username = username).first()
    if not user:
        return "User not found.", 404
    
    if request.method == 'POST':
        new_pw = request.form['password']
        # hash and update
        user.password = generate_password_hash(new_pw)
        db.session.commit()
        return redirect('/login')
    
    return render_template ('reset_password.html', token = token)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/login')        

# Routes
@app.route('/', methods=['GET'])
@login_required
def index():
    transactions = Transaction.query.filter_by(user_id=current_user.id).all()

    # Compute totals
    total_income = sum (t.amount for t in transactions if t.type == "income")
    total_expense = sum (t.amount for t in transactions if t.type == "expense")
    balance = total_income - total_expense

    return render_template('index.html', transactions=transactions, total_income = total_income, total_expense = total_expense, balance = balance)

@app.route('/add', methods=['POST'])
@login_required
def add():
    date = request.form['date']
    category = request.form['category']
    amount = float(request.form['amount'])
    t_type = request.form['type']

    new_transaction = Transaction(
        date = date,
        category = category,
        amount = amount,
        type = t_type,
        user_id = current_user.id
    )

    db.session.add(new_transaction)
    db.session.commit()
    return redirect('/')

@app.route('/delete/<int:id>')
@login_required
def delete(id):
    transaction = Transaction.query.get(id)

    # Security check
    if transaction.user_id != current_user.id:
        return "Unauthorized action.", 403
    
    db.session.delete(transaction)
    db.session.commit()
    return redirect('/')

# Run the Flask app
if __name__ == '__main__':
    app.run(debug=True)
