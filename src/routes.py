from flask import Blueprint
from src.controllers.auth_controller import authbp

api = Blueprint("api", __name__)

api.register_blueprint(authbp, url_prefix="/auth")