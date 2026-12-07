from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
# Configure SQLite database for portability
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///budget.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# Define the Transaction model
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(10), nullable=False)  # 'income' or 'expense'
    date = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'description': self.description,
            'amount': self.amount,
            'type': self.type,
            'date': self.date.strftime('%Y-%m-%d')
        }


# Create tables
with app.app_context():
    db.create_all()


# API Endpoint: Add a transaction
@app.route('/transactions', methods=['POST'])
def add_transaction():
    data = request.get_json()
    if not data or 'amount' not in data or 'type' not in data:
        return jsonify({'error': 'Missing required fields'}), 400

    new_transaction = Transaction(
        description=data.get('description', ''),
        amount=data['amount'],
        type=data['type']
    )

    db.session.add(new_transaction)
    db.session.commit()

    return jsonify({'message': 'Transaction added successfully', 'transaction': new_transaction.to_dict()}), 201


# API Endpoint: Get summary
@app.route('/summary', methods=['GET'])
def get_summary():
    income = db.session.query(db.func.sum(Transaction.amount)).filter_by(type='income').scalar() or 0
    expense = db.session.query(db.func.sum(Transaction.amount)).filter_by(type='expense').scalar() or 0
    balance = income - expense

    return jsonify({
        'total_income': income,
        'total_expense': expense,
        'balance': balance
    })


if __name__ == '__main__':
    app.run(debug=True)