from marshmallow import Schema, fields

# -----------------------------
# Course Item Schemas
# -----------------------------
class PlainCourse_ItemSchema(Schema):
    course_item_id = fields.Str(dump_only=True, attribute="course_item_id")
    name = fields.Str(required=True)
    type = fields.Str(required=True)


class Course_ItemUpdateSchema(Schema):
    name = fields.Str(required=True)
    type = fields.Str(required=True)


# -----------------------------
# Specialization Schemas
# -----------------------------
class PlainSpecialization_Schema(Schema):
    specialization_id = fields.Str(dump_only=True, attribute="specialization_id")
    name = fields.Str(required=True)


class Course_ItemSchema(PlainCourse_ItemSchema):
    specialization_id = fields.Str(required=True, load_only=True)
    specialization = fields.Nested(
        lambda: PlainSpecialization_Schema(),
        dump_only=True
    )


class Specialization_Schema(PlainSpecialization_Schema):
    course_items = fields.List(
        fields.Nested(lambda: PlainCourse_ItemSchema()),
        dump_only=True
    )


# -----------------------------
# JWT User Schemas
# -----------------------------
class UserRegisterSchema(Schema):
    username = fields.Str(required=True)
    password = fields.Str(required=True, load_only=True)
    role = fields.Str(required=True)   # <-- NEW: "student", "head_of_department", "admin"


class UserLoginSchema(Schema):
    username = fields.Str(required=True)
    password = fields.Str(required=True, load_only=True)
