from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config


# Create database object
db = SQLAlchemy()


def create_app():

    # Create Flask app
    app = Flask(__name__)


    # Load configuration
    app.config.from_object(Config)


    # Connect SQLAlchemy with Flask
    db.init_app(app)


    # Register routes
    from app.routes import main

    app.register_blueprint(main)


    # Create PostgreSQL tables automatically
    with app.app_context():

        from app import models

        db.create_all()


    return app