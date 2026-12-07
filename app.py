
from flask import Flask, redirect, url_for
from flask_mail import Mail

from config import Config
from database import db
from utils.security import bcrypt

from routes.auth import auth
from routes.admin import admin
from routes.user import user


# Initialize Flask Application
app = Flask(__name__)

# Load Configuration
app.config.from_object(Config)

# Initialize Extensions
db.init_app(app)
bcrypt.init_app(app)
mail = Mail(app)

# Register Blueprints
app.register_blueprint(auth, url_prefix="/auth")
app.register_blueprint(admin, url_prefix="/admin")
app.register_blueprint(user)

# Create Database Tables
with app.app_context():
    db.create_all()


# Home Page - Redirect to User Dashboard
@app.route("/")
def home():
    return redirect(url_for("user.dashboard"))


# Run Application
if __name__ == "__main__":
    app.run(debug=True)
