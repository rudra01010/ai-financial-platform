from flask import Flask, render_template, request, jsonify
import pickle

app = Flask(__name__)

# Load model safely
try:
    model = pickle.load(open('model.pkl', 'rb'))
except:
    model = None

@app.route('/')
def home():
    return render_template('index.html')

# 🔹 Loan Prediction + Risk Score
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        income = float(data['income'])
        expenses = float(data['expenses'])

        if not model:
            return jsonify({'result': "Model not loaded ❌", 'advice': ""})

        prediction = model.predict([[income, expenses]])

        # Risk Score (simple logic)
        savings = income - expenses
        if savings > 20000:
            risk = "Low Risk"
        elif savings > 5000:
            risk = "Medium Risk"
        else:
            risk = "High Risk"

        if prediction[0] == 1:
            result = "Eligible for Loan ✅"
            advice = "Your finances look stable. Loan approval chances are high."
        else:
            result = "Not Eligible ❌"
            advice = "Reduce expenses or increase income before applying."

        return jsonify({
            'result': result,
            'advice': advice,
            'risk': risk
        })

    except Exception as e:
        return jsonify({'result': "Error processing request ❌", 'advice': str(e)})


# 🔹 Chatbot
@app.route('/chat', methods=['POST'])
def chat():
    msg = request.get_json()['message'].lower()

    if "loan" in msg:
        reply = "A loan is borrowed money that must be repaid with interest."
    elif "save" in msg:
        reply = "Try saving at least 20% of your income."
    elif "expense" in msg:
        reply = "Track and reduce unnecessary expenses."
    else:
        reply = "I can help with loans, savings, and expenses."

    return jsonify({'reply': reply})


# 🔹 Fraud Detection
@app.route('/fraud', methods=['POST'])
def fraud():
    try:
        data = request.get_json()

        amount = float(data['amount'])
        location = data['location'].lower()
        time = int(data['time'])

        risk_score = 0

        if amount > 50000:
            risk_score += 40
        if time < 6 or time > 22:
            risk_score += 30
        if location != "home":
            risk_score += 30

        if risk_score >= 70:
            result = "High Risk ⚠️ Possible Fraud"
        elif risk_score >= 40:
            result = "Medium Risk ⚠️"
        else:
            result = "Low Risk ✅ Safe"

        return jsonify({'result': result, 'risk': risk_score})

    except:
        return jsonify({'result': "Invalid input ❌", 'risk': 0})


# 🔹 Deployment-safe run
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)