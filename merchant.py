from flask import Flask, render_template, request, jsonify
import requests, base64
from helpers import encrypt_message

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('checkout.html')

@app.route('/pay', methods=['POST'])
def pay():
    data = request.form
    payment_info = f"{data['name']}|{data['card_number']}|{data['amount']}"
    encrypted_payment_info = encrypt_message(payment_info, 'certs/bank_pub.pem')
    payload = {"encrypted_payment_info": base64.b64encode(encrypted_payment_info).decode()}
    
    bank_response = requests.post("http://127.0.0.1:5001/process_payment", json=payload)
    return jsonify(bank_response.json())

if __name__ == '__main__':
    app.run(port=5000)
