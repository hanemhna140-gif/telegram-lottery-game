from flask import Flask, send_file, jsonify
import random

app = Flask(__name__)

user_scores = {}

@app.route('/')
def home():
    # تعديل لقراءة الملف مباشرة بجانب الكود بدون مجلدات معقدة
    return send_file('index.html')

@app.route('/play/<user_id>', methods=['POST'])
def play_lottery(user_id):
    winning_numbers = [random.randint(1, 3) for _ in range(3)]
    user_numbers = [random.randint(1, 3) for _ in range(3)]
    
    is_winner = user_numbers == winning_numbers
    prize = 1000 if is_winner else 0
    
    user_scores[user_id] = user_scores.get(user_id, 0) + prize
    
    return jsonify({
        "winning_numbers": winning_numbers,
        "user_numbers": user_numbers,
        "is_winner": is_winner,
        "current_balance": user_scores[user_id]
    })

if __name__ == '__main__':
    app.run(debug=True)
