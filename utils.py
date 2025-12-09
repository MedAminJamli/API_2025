from functools import wraps
from flask_jwt_extended import get_jwt, verify_jwt_in_request
from flask_smorest import abort

def role_required(*roles):
    """
    Decorator to allow access only to users with specified roles.
    Usage: @role_required("admin", "head_of_department")
    """
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            if claims.get("role") not in roles:
                abort(403, message="You do not have access to this resource.")
            return fn(*args, **kwargs)
        return wrapper
    return decorator
