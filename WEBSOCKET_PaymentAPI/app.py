from flask import Flask, jsonify, request,render_template
from database import db
from datetime import datetime, timedelta
from payments.pix import Pix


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
    return jsonify({"message": "payment as been confirmed"})

@app.route("/payment/pix/view/<int:payment_id>", methods = ["GET"])
def pix_page(payment_id):
    return render_template('payment.html')

@app.route("/payment_view/<int:payment_id>", methods = ["GET"])
def view_qrcode(payment_id):
    return send_file(f'static/img{file_name}.png', mimetype='image/png')



if __name__ == "__main__":
    app.run(debug=True)
