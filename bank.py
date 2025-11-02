from flask import Flask, request, jsonify
from helpers import decrypt_message
import base64

app = Flask(__name__)

@app.route('/process_payment', methods=['POST'])
def process_payment():
    data = request.json
    encrypted_data = base64.b64decode(data['encrypted_payment_info'])
    decrypted = decrypt_message(encrypted_data, 'certs/bank.key.pem')
    print(f"Bank received payment info: {decrypted}")

    card_number = decrypted.split('|')[1]
    if int(card_number[-1]) % 2 == 0:
        return jsonify({"status": "APPROVED"})
    else:
        return jsonify({"status": "DECLINED"})

if __name__ == '__main__':
    app.run(port=5001)
