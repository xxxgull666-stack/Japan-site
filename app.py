from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# НОВЫЙ МАРШРУТ ДЛЯ ВТОРОЙ СТРАНИЦЫ
@app.route('/hiragana')
def hiragana():
    return render_template('hiragana.html')

if __name__ == '__main__':
    app.run(debug=True)