from data import db_session
from data.users import User
from data.jobs import Jobs
import datetime as dt
from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'


@app.route('/jobs')
def jobs():
    db_sess = db_session.create_session()
    return render_template('jobs.html', jobs=db_sess.query(Jobs).all())


def main():
    app.run(port=8080, host='0.0.0.0')


if __name__ == '__main__':
    db_session.global_init(f'db/mars_explorer.db')
    main()
