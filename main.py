from flask import Flask, render_template

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'

cnt = 0

@app.route('/answer', methods=['POST', 'GET'])
@app.route('/auto_answer', methods=['POST', 'GET'])
def auto_answer():
    slovar = {
        'title': "Анкета",
        'surname': "Watny",
        'name': "Mark",
        'education': 'выше среднего',
        'profession': 'штурман марсохода',
        'sex': 'male',
        "motivation": 'Всегда мечтал застрять на Марсе',
        "ready": 'True',
    }
    return render_template('auto_answer.html', **slovar)


if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')
