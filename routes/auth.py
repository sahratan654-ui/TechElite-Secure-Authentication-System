from flask import Blueprint, request, jsonify

from database import db
from models import User, OTP
from utils.security import hash_password
from utils.otp import generate_otp

auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["POST"])
def register():

    data = request.get_json() or {}

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({
            "message": "All fields are required."
        }), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({
            "message": "Email already registered."
        }), 409

    hashed_password = hash_password(password)

    new_user = User(
        username=username,
        email=email,
        password=hashed_password,
        is_verified=False
    )

    db.session.add(new_user)
    db.session.commit()

    otp_code, expiry = generate_otp()

    otp = OTP(
        user_id=new_user.id,
        otp_code=otp_code,
        expires_at=expiry,
        is_used=False
    )

    db.session.add(otp)
    db.session.commit()

    return jsonify({
        "message": "Registration successful.",
        "otp": otp_code
    }), 201