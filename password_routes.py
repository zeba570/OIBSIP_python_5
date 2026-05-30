from flask import Blueprint

from password_controller import generate_password_api
from password_controller import get_history

password_bp = Blueprint("password_bp", __name__)

password_bp.route("/generate", methods=["POST"])(generate_password_api)

password_bp.route("/history", methods=["GET"])(get_history)