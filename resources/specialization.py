import uuid
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required
from db import db
from schemas import Specialization_Schema, PlainSpecialization_Schema
from models.specialization import SpecializationModel
from utils import role_required  # <-- import RBAC decorator

blp = Blueprint("specializations", __name__, description="Operations on specializations")

# 🔒 Protect the entire blueprint with JWT
@blp.before_request
@jwt_required()
def require_jwt():
    pass


@blp.route("/specialization/<string:specialization_id>")
class Specialization(MethodView):

    @blp.response(200, Specialization_Schema)
    @role_required("student", "admin")  # student can GET, admin can also GET
    def get(self, specialization_id):
        specialization = SpecializationModel.query.filter_by(specialization_id=specialization_id).first()
        if not specialization:
            abort(404, message="Specialization not found.")
        return specialization

    @role_required("admin")  # only admin can delete
    @blp.response(200)
    def delete(self, specialization_id):
        specialization = SpecializationModel.query.filter_by(specialization_id=specialization_id).first()
        if not specialization:
            abort(404, message="Specialization not found.")
        db.session.delete(specialization)
        db.session.commit()
        return {"message": "Specialization deleted."}

    @role_required("admin")  # only admin can put
    @blp.arguments(PlainSpecialization_Schema)
    @blp.response(200, Specialization_Schema)
    def put(self, specialization_data, specialization_id):
        specialization = SpecializationModel.query.filter_by(specialization_id=specialization_id).first()
        if not specialization:
            abort(404, message="Specialization not found.")

        for key, value in specialization_data.items():
            setattr(specialization, key, value)

        db.session.commit()
        return specialization


@blp.route("/specialization")
class SpecializationList(MethodView):

    @blp.response(200, Specialization_Schema(many=True))
    @role_required("student", "admin")  # GET allowed for both
    def get(self):
        return SpecializationModel.query.all()

    @role_required("admin")  # only admin can post
    @blp.arguments(Specialization_Schema)
    @blp.response(201, Specialization_Schema)
    def post(self, specialization_data):
        # Prevent duplicate specialization names
        existing = SpecializationModel.query.filter_by(name=specialization_data.get("name")).first()
        if existing:
            abort(400, message="Specialization already exists.")

        specialization = SpecializationModel(**specialization_data)
        db.session.add(specialization)
        db.session.commit()
        return specialization
