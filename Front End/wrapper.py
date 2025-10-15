from functools import wraps
from flask import Flask, redirect, request
import requests

app = Flask(__name__)

BACKEND_CHECK_URL = "http://127.0.0.1:5000/check"


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        try:
            # Forward user's cookies so backend sees the session
            resp = requests.get(BACKEND_CHECK_URL, cookies=request.cookies)
            data = resp.json()
        except Exception:
            # If the check fails, treat as not logged in
            return redirect("/")

        if data.get("logged_in") is True:
            return f(*args, **kwargs)

        return redirect("/")  # Not logged in → redirect

    return wrapper


def not_logged_in_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        try:
            resp = requests.get(BACKEND_CHECK_URL, cookies=request.cookies)
            data = resp.json()
        except Exception:
            # If the check fails, treat as not logged in
            return f(*args, **kwargs)

        if data.get("logged_in") is False:
            return f(*args, **kwargs)

        return redirect("/productspage")  # Already logged in → redirect

    return wrapper
