
from flask import Blueprint, render_template

user = Blueprint("user", __name__)

@user.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        username="TechElite User"
    )
