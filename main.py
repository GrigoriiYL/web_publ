# !ЛОГИН КАПИТАНА cap ПАРОЛЬ 123

from flask import Flask, render_template, redirect, request
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'


class LoginForm(FlaskForm):
    username = StringField('Логин', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    cap = StringField('Логин капитана', validators=[DataRequired()])
    cap_pas = PasswordField('Пароль капитана', validators=[DataRequired()])
    submit = SubmitField('Войти')


@app.route('/success')
def success():
    return '<h1>Успешных вход</h1>'


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        if request.form.get('cap') == 'cap' and request.form.get('cap_pas') == '123':
            return redirect('/success')
        form = LoginForm()
    return render_template('login_astro.html', title='Авторизация', form=form)


@app.route('/distribution')
def distribution():
    return render_template('distribution.html',
                           crew=['Ридли Скотт', "Энди Уир", "Марк Уотни", "Венката Капур", "Тедди Сандерс", "Шон Бин"])


@app.route('/table/<male>/<int:age>')
def table(male, age):
    return render_template('room.html', age=age, male=male)


if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')
