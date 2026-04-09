import os
import secrets
from flask import Flask, render_template, request, redirect, url_for, session
from file_parser import parse_file
from quiz_generator import generate_quiz_from_text

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['UPLOAD_FOLDER'] = 'uploads'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/generate-quiz', methods=['POST'])
def generate_quiz():
    if 'document' not in request.files:
        return redirect(url_for('index'))
    file = request.files['document']
    if file.filename == '':
        return redirect(url_for('index'))
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(file_path)
    
    try:
        text = parse_file(file_path)
        quiz_data = generate_quiz_from_text(text)
        session['quiz_data'] = quiz_data
        session['score'] = None
    except Exception as e:
        return str(e)
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
            
    return redirect(url_for('quiz'))

@app.route('/quiz')
def quiz():
    if 'quiz_data' not in session or not session['quiz_data']:
        return redirect(url_for('index'))
    return render_template('quiz.html', quiz=session['quiz_data'])

@app.route('/submit', methods=['POST'])
def submit():
    if 'quiz_data' not in session:
        return redirect(url_for('index'))
    
    quiz_data = session['quiz_data']
    score = 0
    total = len(quiz_data)
    
    for i, q in enumerate(quiz_data):
        user_answer = request.form.get(f"question_{i}")
        if user_answer == q['answer']:
            score += 1
            
    session['score'] = {
        'total': total,
        'correct': score,
        'wrong': total - score,
        'percentage': round((score / total) * 100) if total > 0 else 0
    }
    return redirect(url_for('result'))

@app.route('/result')
def result():
    if 'score' not in session:
        return redirect(url_for('index'))
    return render_template('result.html', score=session['score'])

if __name__ == '__main__':
    app.run(debug=True)
