from flask import Flask, jsonify
from database import db


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'SECRET_KEY_WEBSOCKET'


db.init_app(app)


@app.route("/payment/pix", methods = ["POST"])
def payment_pix():
    return jsonify({"message": "payment as been created"})

@app.route("/payment/pix/confirmation", methods = ["POST"])
def confirmation_pix():
    return jsonify({"message": "payment as been confirmed"})

@app.route("/payment/pix/view/<int:payment_id>", methods = ["GET"])
def pix_page(payment_id):
    return "payment pix"

if __name__ == "__main__":
    app.run(debug=True)
