"""Creates the Flask app and connects all parts together."""
from flask import Flask, render_template
from app.config import Config
from app import db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # Import here so the blueprints load after the app exists
    from app.routes import auth, passenger, driver, admin
    app.register_blueprint(auth.bp)
    app.register_blueprint(passenger.bp)
    app.register_blueprint(driver.bp)
    app.register_blueprint(admin.bp)

    @app.errorhandler(403)
    def forbidden(e):
        return render_template("error.html", code=403,
                               message="You are not allowed to open this page."), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template("error.html", code=404,
                               message="Page not found."), 404

    return app
