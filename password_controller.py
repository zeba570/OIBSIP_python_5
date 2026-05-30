from flask import request, jsonify

from password_service import create_password
from password_service import fetch_history

def generate_password_api():

    data = request.json

    password, strength = create_password(
        data.get("length"),
        data.get("upper"),
        data.get("lower"),
        data.get("digits"),
        data.get("symbols"),
        data.get("exclude")
    )

    return jsonify({
        "password": password,
        "strength": strength
    })

def get_history():

    return jsonify(fetch_history())