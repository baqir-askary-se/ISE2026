from flask import Blueprint, render_template, session
from app.security import login_required
from app.db import fetch_one

bp = Blueprint("driver", __name__, url_prefix="/driver")


@bp.route("/")
@login_required("DRIVER")
def home():
    driver = fetch_one(
        "SELECT vehicle_plate, vehicle_model, approval_status, driver_status "
        "FROM drivers WHERE user_id = %s", (session["user_id"],))
    return render_template("driver_home.html", driver=driver)
