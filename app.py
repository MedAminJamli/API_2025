from flask import Flask
from flask_smorest import Api
from flask_jwt_extended import JWTManager
from db import db
import os
import models  # Ensure models are imported so SQLAlchemy registers them
from resources.course_item import blp as CourseItemBlueprint
from resources.specialization import blp as SpecializationBlueprint
from resources.user import blp as UserBlueprint   # <-- user routes (register, login)

def create_app(db_url=None):

    app = Flask(__name__)

    # -------------------------
    #  Flask-Smorest / Swagger
    # -------------------------
    app.config["PROPAGATE_EXCEPTIONS"] = True
    app.config["API_TITLE"] = "Specialization REST API"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.3"
    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui/"
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

    # -------------------------
    #  Database
    # -------------------------
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url or os.getenv(
        "DATABASE_URL", "sqlite:///data.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # -------------------------
    #  JWT Configuration
    # -------------------------
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "change-this-secret")  

    # Init extensions
    db.init_app(app)
    jwt = JWTManager(app)   # <-- JWT activated
    api = Api(app)

    # Create tables
    with app.app_context():
        db.create_all()

    # -------------------------
    #  Register Blueprints
    # -------------------------
    api.register_blueprint(UserBlueprint)           # user routes (register, login)
    api.register_blueprint(CourseItemBlueprint)    # course items
    api.register_blueprint(SpecializationBlueprint) # specializations

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
