from flask import Flask, render_template, request, redirect, url_for, session, flash
from sqlalchemy import create_engine, text
from werkzeug.security import generate_password_hash, check_password_hash
import random

app = Flask(__name__)
app.secret_key = "cats&dogsarecool"

engine = create_engine(
    "mysql://root:cset155@localhost/bankdb",
    echo=True,
    pool_pre_ping=True
)

def init_db():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE,
            password VARCHAR(255),
            first_name VARCHAR(50),
            last_name VARCHAR(50),
            ssn VARCHAR(20),
            address VARCHAR(255),
            phone VARCHAR(20),
            approved BOOLEAN DEFAULT FALSE,
            is_admin BOOLEAN DEFAULT FALSE,
            balance FLOAT DEFAULT 0,
            account_number VARCHAR(20)
        )
        """))

        result = conn.execute(text("SELECT * FROM users WHERE is_admin = TRUE"))
        if not result.fetchone():
            conn.execute(text("""
                INSERT INTO users (username, password, is_admin, approved, first_name, last_name)
                VALUES (:username, :password, TRUE, TRUE, :first_name, :last_name)
            """), {
                "username": "admin",
                "password": generate_password_hash("admin123"),
                "first_name": "System",
                "last_name": "Admin"
            })
            conn.commit()

def generate_account_number():
    while True:
        acc_num = str(random.randint(1000000000, 9999999999))
        with engine.connect() as conn:
            result = conn.execute(text("SELECT id FROM users WHERE account_number = :acc"), {"acc": acc_num})
            if not result.fetchone():
                return acc_num

@app.route("/")
def base():
    if "user_id" in session:
        return render_template("base.html")
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = request.form
        
        with engine.connect() as conn:
            existing = conn.execute(text("SELECT id FROM users WHERE username = :username"), 
                                  {"username": data["username"]}).fetchone()
            if existing:
                flash("Username already exists.", "error")
                return redirect(url_for("register"))
            
            conn.execute(text("""
                INSERT INTO users (
                    username, password, first_name, last_name,
                    ssn, address, phone
                ) VALUES (
                    :username, :password, :first_name, :last_name,
                    :ssn, :address, :phone
                )
            """), {
                "username": data["username"],
                "password": generate_password_hash(data["password"]),
                "first_name": data["first_name"],
                "last_name": data["last_name"],
                "ssn": data["ssn"],
                "address": data["address"],
                "phone": data["phone"]
            })
            conn.commit()
        
        flash("Account submitted for approval.", "success")
        return redirect(url_for("login"))
    
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        data = request.form
        
        with engine.connect() as conn:
            result = conn.execute(text("SELECT * FROM users WHERE username = :username"), 
                                {"username": data["username"]})
            user = result.fetchone()
        
        if user and check_password_hash(user.password, data["password"]):
            if not user.approved:
                flash("Account pending approval.", "warning")
                return redirect(url_for("login"))
            
            session["user_id"] = user.id
            session["is_admin"] = user.is_admin
            session["username"] = user.username
            
            flash(f"Welcome back, {user.first_name}!", "success")
            
            if user.is_admin:
                return redirect(url_for("admin"))
            return redirect(url_for("dashboard"))
        
        flash("Invalid credentials.", "error")
        return redirect(url_for("login"))
    
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    if session.get("is_admin"):
        return redirect(url_for("admin"))
    
    return render_template("dashboard.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))

@app.route("/admin")
def admin():
    if "user_id" not in session or not session.get("is_admin"):
        return redirect(url_for("login"))
    
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT id, username, first_name, last_name, ssn, address, phone
            FROM users
            WHERE approved = FALSE AND is_admin = FALSE
        """))
        users = result.fetchall()
    
    return render_template("admin.html", users=users)

@app.route("/approve/<int:user_id>")
def approve_user(user_id):
    if "user_id" not in session or not session.get("is_admin"):
        return redirect(url_for("login"))
    
    account_number = generate_account_number()
    
    with engine.connect() as conn:
        conn.execute(text("""
            UPDATE users
            SET approved = TRUE, account_number = :acc
            WHERE id = :id AND is_admin = FALSE
        """), {
            "acc": account_number,
            "id": user_id
        })
        conn.commit()
    
    flash(f"User approved. Account number: {account_number}", "success")
    return redirect(url_for("admin"))

@app.route("/my_account")
def my_account():
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT username, first_name, last_name, ssn,
                   address, phone, balance, account_number
            FROM users
            WHERE id = :id
        """), {"id": session["user_id"]})
        user = result.fetchone()
    
    return render_template("my_account.html", user=user)

@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    if request.method == "POST":
        data = request.form
        
        try:
            amount = float(data["amount"])
            if amount <= 0:
                flash("Amount must be greater than 0.", "error")
                return redirect(url_for("deposit"))
        except:
            flash("Invalid amount.", "error")
            return redirect(url_for("deposit"))
        
        with engine.connect() as conn:
            conn.execute(text("""
                UPDATE users
                SET balance = balance + :amount
                WHERE id = :id
            """), {
                "amount": amount,
                "id": session["user_id"]
            })
            conn.commit()
        
        flash(f"Deposited ${amount:.2f} successfully.", "success")
        return redirect(url_for("dashboard"))
    
    return render_template("deposit.html")

@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    if request.method == "POST":
        data = request.form
        target_acc = data["account_number"]
        
        try:
            amount = float(data["amount"])
            if amount <= 0:
                flash("Amount must be greater than 0.", "error")
                return redirect(url_for("transfer"))
        except:
            flash("Invalid amount.", "error")
            return redirect(url_for("transfer"))
        
        with engine.connect() as conn:
            sender = conn.execute(text("SELECT balance FROM users WHERE id = :id"), 
                                {"id": session["user_id"]}).fetchone()
            
            recipient = conn.execute(text("SELECT id FROM users WHERE account_number = :acc AND approved = TRUE"), 
                                   {"acc": target_acc}).fetchone()
            
            if not recipient:
                flash("Recipient account not found.", "error")
                return redirect(url_for("transfer"))
            
            if sender.balance < amount:
                flash("Insufficient funds.", "error")
                return redirect(url_for("transfer"))
            
            conn.execute(text("UPDATE users SET balance = balance - :amount WHERE id = :id"), 
                        {"amount": amount, "id": session["user_id"]})
            
            conn.execute(text("UPDATE users SET balance = balance + :amount WHERE id = :id"), 
                        {"amount": amount, "id": recipient.id})
            
            conn.commit()
        
        flash(f"Transferred ${amount:.2f} successfully.", "success")
        return redirect(url_for("dashboard"))
    
    return render_template("transfer.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)