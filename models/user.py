from db import db
import uuid

class UserModel(db.Model):
    __tablename__ = "users"

    id = db.Column(db.String, primary_key=True, default=lambda: uuid.uuid4().hex)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)  # hashed password
    role = db.Column(db.String(50), nullable=False)  # <-- NEW: "student", "head_of_department", "admin"
