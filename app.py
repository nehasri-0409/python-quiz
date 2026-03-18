from flask import Flask, render_template, request, jsonify, session
import json
import random

app = Flask(__name__)
app.secret_key = 'python_quiz_secret_2024'

QUESTIONS = [
    {
        "id": 1,
        "question": "What is the output of: print(type([]))?",
        "options": ["<class 'list'>", "<class 'array'>", "<class 'tuple'>", "<class 'dict'>"],
        "answer": 0,
        "explanation": "[] creates an empty list in Python. type([]) returns <class 'list'>.",
        "difficulty": "easy"
    },
    {
        "id": 2,
        "question": "Which of the following is used to define a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "answer": 1,
        "explanation": "The 'def' keyword is used to define functions in Python.",
        "difficulty": "easy"
    },
    {
        "id": 3,
        "question": "What does the 'self' parameter in a class method refer to?",
        "options": ["The class itself", "The current instance of the class", "A static variable", "The parent class"],
        "answer": 1,
        "explanation": "'self' refers to the current instance of the class and is used to access instance attributes and methods.",
        "difficulty": "medium"
    },
    {
        "id": 4,
        "question": "What is the output of: print(2 ** 3)?",
        "options": ["6", "8", "9", "5"],
        "answer": 1,
        "explanation": "** is the exponentiation operator. 2 ** 3 = 2³ = 8.",
        "difficulty": "easy"
    },
    {
        "id": 5,
        "question": "Which method is used to add an element to the end of a list?",
        "options": ["add()", "push()", "append()", "insert()"],
        "answer": 2,
        "explanation": "The append() method adds an element to the end of a list.",
        "difficulty": "easy"
    },
    {
        "id": 6,
        "question": "What is a lambda function in Python?",
        "options": ["A named function", "An anonymous function", "A recursive function", "A generator function"],
        "answer": 1,
        "explanation": "Lambda functions are small anonymous (unnamed) functions defined with the 'lambda' keyword.",
        "difficulty": "medium"
    },
    {
        "id": 7,
        "question": "What does the 'yield' keyword do in Python?",
        "options": ["Returns a value and exits", "Pauses execution and returns a value", "Raises an exception", "Imports a module"],
        "answer": 1,
        "explanation": "'yield' turns a function into a generator, pausing execution and returning a value each time it's called.",
        "difficulty": "hard"
    },
    {
        "id": 8,
        "question": "What is the difference between a list and a tuple?",
        "options": ["No difference", "Lists are immutable, tuples are mutable", "Lists are mutable, tuples are immutable", "Tuples can hold more elements"],
        "answer": 2,
        "explanation": "Lists are mutable (can be changed), while tuples are immutable (cannot be changed after creation).",
        "difficulty": "easy"
    },
    {
        "id": 9,
        "question": "What does *args allow in a function?",
        "options": ["Named keyword arguments", "Variable number of positional arguments", "Default arguments", "Required arguments only"],
        "answer": 1,
        "explanation": "*args allows a function to accept a variable number of positional arguments as a tuple.",
        "difficulty": "medium"
    },
    {
        "id": 10,
        "question": "What is the output of: print(bool(0))?",
        "options": ["True", "False", "0", "None"],
        "answer": 1,
        "explanation": "bool(0) returns False. In Python, 0 is falsy. Any non-zero number is truthy.",
        "difficulty": "easy"
    },
    {
        "id": 11,
        "question": "Which of these is a correct way to open a file in Python?",
        "options": ["open('file.txt', 'r')", "File.open('file.txt')", "read('file.txt')", "fopen('file.txt', 'r')"],
        "answer": 0,
        "explanation": "open('file.txt', 'r') is the correct syntax. 'r' means read mode.",
        "difficulty": "easy"
    },
    {
        "id": 12,
        "question": "What is a decorator in Python?",
        "options": ["A design pattern", "A function that modifies another function", "A class attribute", "A module import"],
        "answer": 1,
        "explanation": "A decorator is a function that takes another function and extends or modifies its behavior without explicitly changing it.",
        "difficulty": "hard"
    },
    {
        "id": 13,
        "question": "What does 'PEP 8' refer to?",
        "options": ["Python Enhancement Protocol 8", "Python Style Guide", "Python Error Protocol", "Python Extension Package 8"],
        "answer": 1,
        "explanation": "PEP 8 is the Style Guide for Python Code, providing conventions for writing clean, readable Python code.",
        "difficulty": "medium"
    },
    {
        "id": 14,
        "question": "What is the output of: list(range(1, 10, 2))?",
        "options": ["[1, 3, 5, 7, 9]", "[1, 2, 4, 6, 8]", "[2, 4, 6, 8]", "[1, 3, 5, 7]"],
        "answer": 0,
        "explanation": "range(1, 10, 2) generates numbers from 1 to 9 with step 2: 1, 3, 5, 7, 9.",
        "difficulty": "medium"
    },
    {
        "id": 15,
        "question": "What is the GIL in Python?",
        "options": ["General Import Library", "Global Interpreter Lock", "Generic Iteration Loop", "Global Index List"],
        "answer": 1,
        "explanation": "GIL (Global Interpreter Lock) is a mutex that prevents multiple native threads from executing Python bytecodes simultaneously.",
        "difficulty": "hard"
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    questions = random.sample(QUESTIONS, min(10, len(QUESTIONS)))
    session['quiz_questions'] = [q['id'] for q in questions]
    session['score'] = 0
    return render_template('quiz.html', total=len(questions))

@app.route('/api/question/<int:index>')
def get_question(index):
    if 'quiz_questions' not in session:
        return jsonify({'error': 'No active quiz'}), 400
    question_ids = session['quiz_questions']
    if index >= len(question_ids):
        return jsonify({'done': True})
    q_id = question_ids[index]
    q = next(q for q in QUESTIONS if q['id'] == q_id)
    return jsonify({
        'id': q['id'],
        'question': q['question'],
        'options': q['options'],
        'difficulty': q['difficulty'],
        'index': index,
        'total': len(question_ids)
    })

@app.route('/api/answer', methods=['POST'])
def check_answer():
    data = request.json
    q_id = data.get('question_id')
    user_answer = data.get('answer')
    q = next((q for q in QUESTIONS if q['id'] == q_id), None)
    if not q:
        return jsonify({'error': 'Question not found'}), 404
    is_correct = user_answer == q['answer']
    if is_correct:
        session['score'] = session.get('score', 0) + 1
    return jsonify({
        'correct': is_correct,
        'correct_answer': q['answer'],
        'explanation': q['explanation'],
        'score': session.get('score', 0)
    })

@app.route('/results')
def results():
    score = session.get('score', 0)
    total = len(session.get('quiz_questions', []))
    return render_template('results.html', score=score, total=total)

if __name__ == '__main__':
    app.run(debug=True)