from flask import Blueprint

user = Blueprint("user", __name__)


@user.route("/dashboard")
def dashboard():

    return "User Dashboard"