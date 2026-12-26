from flask import Flask, jsonify, request
from database import db
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'SECRET_KEY_WEBSOCKET'


db.init_app(app)


@app.route("/payment/pix", methods = ["POST"])
def payment_pix():
    data = request.json()
    
    if 'value' not in data:
        return jsonify({'message':'valor inválido'}),400
    
    expiration_date = datetime.now() + timedelta(minutes = 30)
    
    new_payment = Payment(value=data['value'], expiration_date=['expiration_date'])
    db.session.add(new_payment)
    db.session.commit()
    return jsonify({"message": "payment as been created",
                    "payment":new_payment.to_dict()})

@app.route("/payment/pix/confirmation", methods = ["POST"])
def confirmation_pix():
    return jsonify({"message": "payment as been confirmed"})

@app.route("/payment/pix/view/<int:payment_id>", methods = ["GET"])
def pix_page(payment_id):
    return "payment pix"

if __name__ == "__main__":
    app.run(debug=True)
