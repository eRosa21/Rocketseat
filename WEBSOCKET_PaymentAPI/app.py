from flask import Flask, jsonify, request,render_template
from database import db
from datetime import datetime, timedelta
from payments.pix import Pix
from db_models.payment import Payment
from flask_socketio import SocketIO


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'SECRET_KEY_WEBSOCKET'


db.init_app(app)
SocketIO = SocketIO(app)

with app.app_context():
    db.create_all()


@app.route("/payment/pix", methods = ["POST"])
def payment_pix():
    data = request.json()
    
    if 'value' not in data:
        return jsonify({'message':'valor inválido'}),400
    
    expiration_date = datetime.now() + timedelta(minutes = 30)
    
    pix_obj = Pix()
    data_payment_pix = pix_obj.create_payment()
    new_payment.bank_payment_id = data_payment_pix("bank_payment_id")
    new_payment.qr_code = data_payment_pix("qr_code")
    
    
    
    new_payment = Payment(value=data['value'], expiration_date=['expiration_date'])
    db.session.add(new_payment)
    db.session.commit()
    return jsonify({"message": "payment as been created",
                    "payment":new_payment.to_dict()})

@app.route("/payment/pix/confirmation", methods = ["POST"])
def confirmation_pix():
    data = request.get.json()
    
    if "bank_payment_id" not in data and "value" not in data:
        return jsonify({"message": "Invalid payment data"}),400
    
    payment = Payment.query.filter_by(bank_payment_id=data.get("bank_payment_id")).first()
    
    if not payment or payment.paid == True:
        return jsonify("message":"Payment not found"),404
    
    if data.get("value") != payment.value:
        return jsonify({"message": "Invalid payment data"}),400
    
    payment.paid = True
    db.session.commit()
    socketio.emit(f'payment-confirmed-{payment.id}')
    return jsonify({"message": "payment as been confirmed"})

@app.route("/payment/pix/view/<int:payment_id>", methods = ["GET"])
def pix_page(payment_id):
    payment = Payment.query.get(payment_id)
    
    if not payment:
        return render_template("404.html")
    
    if payment.paid == True:
        return render_template('confirmed_payment.html', 
                               payment_id = "payment.id",
                               value = "payment.value")
    
    return render_template('payment.html',payment_id = payment.id, value = payment.value, 
                           host ="http://127.0.0.1:5000", qrcode = payment.qr_code)

@app.route("/payment_view/<int:payment_id>", methods = ["GET"])
def view_qrcode(payment_id):
    return send_file(f'static/img{file_name}.png', mimetype='image/png')

@socketio.on('connect')
def handle_connect():
    return("Client connected to the server")

@socketio.on('disconnect')
def handle_disconnect():
    return("Client disconnected from the server")

if __name__ == "__main__":
    socketio.run(debug=True,app)