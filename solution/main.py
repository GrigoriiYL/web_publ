from pyexpat.errors import messages
from sqlalchemy.sql.functions import user

from data import db_session
from data.users import User
from data.jobs import Jobs
import datetime as dt
from flask import Flask, render_template, redirect
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired
from forms.user import RegisterForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'


@app.route('/jobs')
def jobs():
    db_sess = db_session.create_session()
    return render_template('jobs.html', jobs=db_sess.query(Jobs).all())


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if form.password.data != form.password_again.data:
            return render_template('register.html', title='Регистрация', form = form, message='Пароли не совпадают')
        db_sess = db_session.create_session()
        if db_sess.query(User).filter(User.email == form.email.data).first():
            return render_template('register.html', title='Регистрация',
                                   form=form,
                                   message="Такой пользователь уже есть")
        user = User(
            surname=form.surname.data,
            name=form.name.data,
            age=form.age.data,
            position=form.position.data,
            speciality=form.speciality.data,
            address=form.address.data,
            email=form.email.data,
        )
        user.set_password(form.password.data)
        db_sess.add(user)
        db_sess.commit()
        return redirect('/good_register')
    return render_template('register.html', title='Регистрация', form=form)

@app.route('/good_register')
def good_register():
    return "<h1>Вы успешно зарегистрировались</h1>"



def main():
    app.run(port=8080, host='0.0.0.0')


if __name__ == '__main__':
    db_session.global_init(f'db/mars_explorer.db')
    main()
