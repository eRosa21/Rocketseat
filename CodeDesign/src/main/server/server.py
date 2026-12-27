from flask import Flask, Blueprint
from src.main.router.calculator import calc_route_bp

app = Flask(__name__)

app.register_blueprint(calc_route_bp)