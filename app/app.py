from flask import Flask, request, jsonify
import sqlite3
from auth import hash_password, verify_password
from mfa import generate_mfa_secret, verify_otp
from rbac import check_permission

app = Flask(__name__)
DB_PATH = "database/users.db"

def get_db():
    return sqlite3.connect(DB_PATH)

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data["username"]
    password = data["password"]

    password_hash = hash_password(password)
    mfa_secret = generate_mfa_secret()

    db = get_db()
    try:
        db.execute(
            "INSERT INTO users (username, password, role, mfa_secret) VALUES (?, ?, ?, ?)",
            (username, password_hash, "user", mfa_secret)
        )
        db.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "User already exists"}), 400

    return jsonify({
        "message": "User registered successfully",
        "mfa_secret": mfa_secret
    })

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data["username"]
    password = data["password"]
    otp = data["otp"]

    db = get_db()
    user = db.execute(
        "SELECT password, mfa_secret FROM users WHERE username=?",
        (username,)
    ).fetchone()

    if not user:
        return jsonify({"error": "Invalid username"}), 401

    if not verify_password(password, user[0]):
        return jsonify({"error": "Invalid password"}), 401

    if not verify_otp(user[1], otp):
        return jsonify({"error": "Invalid OTP"}), 401

    return jsonify({"message": "Login successful"})

@app.route("/admin", methods=["GET"])
def admin():
    role = request.args.get("role")

    if not check_permission(role, "delete"):
        return jsonify({"error": "Access denied"}), 403

    return jsonify({"message": "Admin access granted"})

app.run(debug=True)
