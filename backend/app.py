from flask import Flask, request, jsonify
import stripe, os

app = Flask(__name__)
stripe.api_key = os.getenv("STRIPE_SECRET", "sk_test_xxx")

@app.route("/verify", methods=["POST"])
def verify():
    data = request.json
    voucher = data.get("voucher")
    if voucher == "FREE123":
        return jsonify({"valid": True, "plan": "trial"})
    return jsonify({"valid": False})

@app.route("/pay", methods=["POST"])
def pay():
    data = request.json
    amount = data.get("amount", 500)
    pi = stripe.PaymentIntent.create(
        amount=amount,
        currency="usd",
        payment_method_types=["card"],
    )
    return jsonify({"client_secret": pi.client_secret})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
