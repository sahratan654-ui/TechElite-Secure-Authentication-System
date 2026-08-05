from routes.admin import admin
from routes.user import user

from flask import Flask
from flask_mail import Mail

from config import Config
from database import db

from utils.security import bcrypt

from routes.auth import auth

app = Flask(__name__)

# Load Configuration
app.config.from_object(Config)

# Initialize Database
db.init_app(app)

# Initialize Bcrypt
bcrypt.init_app(app)

# Initialize Mail
mail = Mail(app)

# Register Blueprints
app.register_blueprint(
    auth,
    url_prefix="/auth"
)

# Create Database Tables
with app.app_context():
    db.create_all()

# Home Page
@app.route("/")
def home():
    return """
    <h1>TechElite Secure Authentication System</h1>
    <h2>Backend Running Successfully</h2>
    <p>Email OTP Authentication System</p>
    """

# Run Application
if __name__ == "__main__":
    app.run(
        debug=True
    )