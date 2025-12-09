from flask_smorest import Blueprint, abort
from flask.views import MethodView
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt_identity
)
from passlib.hash import pbkdf2_sha256
from models.user import UserModel
from db import db
from schemas import UserRegisterSchema, UserLoginSchema

blp = Blueprint("Users", "users", description="Operations on users")

@blp.route("/register")
class UserRegister(MethodView):
    @blp.arguments(UserRegisterSchema)
    def post(self, user_data):
        if UserModel.query.filter_by(username=user_data["username"]).first():
            abort(409, message="Username already exists")

        user = UserModel(
            username=user_data["username"],
            password=pbkdf2_sha256.hash(user_data["password"]),
            role=user_data["role"]  # <-- store role
        )

        db.session.add(user)
        db.session.commit()

        return {"message": "User created successfully"}, 201


@blp.route("/login")
class UserLogin(MethodView):
    @blp.arguments(UserLoginSchema)
    def post(self, user_data):
        user = UserModel.query.filter_by(username=user_data["username"]).first()

        if user and pbkdf2_sha256.verify(user_data["password"], user.password):
            # Include role in JWT claims
            additional_claims = {"role": user.role}
            access = create_access_token(identity=user.id, additional_claims=additional_claims)
            refresh = create_refresh_token(identity=user.id)

            return {
                "access_token": access,
                "refresh_token": refresh
            }, 200

        abort(401, message="Invalid credentials")


@blp.route("/refresh")
class TokenRefresh(MethodView):
    @jwt_required(refresh=True)
    def post(self):
        identity = get_jwt_identity()
        # Ideally, also include role in new access token
        user = UserModel.query.get(identity)
        additional_claims = {"role": user.role}
        new_access = create_access_token(identity=identity, additional_claims=additional_claims)
        return {"access_token": new_access}
