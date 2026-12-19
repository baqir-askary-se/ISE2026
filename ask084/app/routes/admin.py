from flask import Blueprint, render_template
from app.security import login_required
from app.db import fetch_all

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/")
@login_required("ADMIN")
def home():
    counts = fetch_all("SELECT role, COUNT(*) AS n FROM users GROUP BY role")
    return render_template("admin_home.html", counts=counts)
