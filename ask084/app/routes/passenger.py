from flask import Blueprint, render_template
from app.security import login_required

bp = Blueprint("passenger", __name__, url_prefix="/passenger")


@bp.route("/")
@login_required("PASSENGER")
def home():
    return render_template("passenger_home.html")
