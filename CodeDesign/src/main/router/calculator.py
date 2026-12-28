from flask import Flask, Blueprint, jsonify, request
from src.calculators.calc1 import Calculator1

calc_route_bp = Blueprint("calc_routes", __name__)

@calc_route_bp.route('/calculator/1', methods = ["POST"])
def calculator_1():
    calc = Calculator1()
    calc.calculate(request)
    return jsonify({"message":"Concluido"}), 200