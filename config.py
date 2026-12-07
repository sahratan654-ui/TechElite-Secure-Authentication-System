import os

class Config:

    # Flask Secret Key
    SECRET_KEY = "tech_elite_secret_key"

    # MySQL Database
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://techelite_user:TechEliteDB2026X9@127.0.0.1/techelite_auth"

    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask Mail Configuration (change these later with your Gmail)
    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = "your_email@gmail.com"
    MAIL_PASSWORD = "your_16_digit_app_password"
    MAIL_DEFAULT_SENDER = "your_email@gmail.com"