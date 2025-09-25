from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder='../frontend/templates')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chapter/<chapter_id>')
def get_chapter(chapter_id):
    return render_template(f'{chapter_id}.html')

@app.route('/api/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('question')
    # In a real application, you would process the question and generate a response.
    # For this prototype, we'll just return a hardcoded answer.
    answer = "Это заглушка для ответа. В будущем здесь будет ответ от ИИ."
    return jsonify({'answer': answer})

if __name__ == '__main__':
    app.run(debug=True, port=5001)