# !ЛОГИН КАПИТАНА cap ПАРОЛЬ 123
import random

from flask import Flask, render_template, redirect, request
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired
import json
import datetime as dt

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'
img_cnt = 3


class LoginForm(FlaskForm):
    username = StringField('Логин', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    cap = StringField('Логин капитана', validators=[DataRequired()])
    cap_pas = PasswordField('Пароль капитана', validators=[DataRequired()])
    submit = SubmitField('Войти')


class GalleryForm(FlaskForm):
    file = FileField("Добавить фото", validators=[FileRequired()])
    submit = SubmitField('Загрузить')


@app.route('/success')
def success():
    return '<h1>Успешных вход</h1>'

n = 0
@app.route('/')
def qwe():
    dt_start = dt.datetime.now()
    while dt.timedelta(seconds=10) > dt.datetime.now() - dt_start:
        continue
    global n
    n += 1
    return f'{n}'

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


@app.route('/galery', methods=['GET', 'POST'])
def galery():
    global img_cnt
    form = GalleryForm()
    if request.method == 'POST':
        f = form.file.data
        img_cnt += 1
        f.save(f'static/img/img{img_cnt}.png')
        return redirect('/galery')
    return render_template('carousel.html', cnt=[i + 1 for i in range(img_cnt)], form=form)


@app.route('/member')
def member():
    with open('templates/crew.json', encoding='utf8') as f:
        js = json.load(f)
    return render_template('member.html', js=js, li=list(js.keys()))


if __name__ == '__main__':
    app.run(port=8080, host='0.0.0.0')
