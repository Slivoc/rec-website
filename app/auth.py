import secrets
from functools import wraps

from flask import abort, redirect, request, session, url_for

from .models import User


def current_user():
    user_id = session.get("admin_user_id")
    if not user_id:
        return None
    return User.query.filter_by(id=user_id, is_active=True).first()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user() is None:
            return redirect(url_for("admin.login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def csrf_token():
    token = session.get("csrf_token")
    if token is None:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


def validate_csrf():
    if request.form.get("csrf_token") != session.get("csrf_token"):
        abort(400)
