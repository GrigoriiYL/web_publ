from data import db_session
from data.users import User
from data.jobs import Jobs
from data.department import Department
import datetime as dt
from flask import Flask, render_template, redirect, request, make_response, jsonify, abort
from flask_wtf import FlaskForm
from forms.user import RegisterForm, LoginForm
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from forms.job_form import AddJobForm
from forms.departments_from import DepartmentsForm
from data import jobs_api

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'

login_manager = LoginManager()
login_manager.init_app(app)


@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found'}), 404)


@app.errorhandler(400)
def bad_request(_):
    return make_response(jsonify({'error': 'Bad Request'}), 400)


@login_manager.user_loader
def load_user(user_id):
    db_sess = db_session.create_session()
    us = db_sess.get(User, user_id)
    db_sess.close()
    return us


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect("/")


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        user = db_sess.query(User).filter(User.email == form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            db_sess.close()
            return redirect("/")
        db_sess.close()
        return render_template('login.html',
                               message="Неправильный логин или пароль",
                               form=form)
    return render_template('login.html', title='Авторизация', form=form)


@app.route('/job_add', methods=["GET", "POST"])
def add_job():
    form = AddJobForm()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        job = Jobs()
        job.team_leader = form.team_leader.data
        job.job = form.job.data
        job.work_size = form.work_size.data
        job.collaborators = form.collaborators.data
        job.start_date = form.start_date.data
        job.end_date = form.end_date.data
        job.is_finished = form.is_finished.data
        db_sess.add(job)
        db_sess.commit()
        db_sess.close()
        return redirect('/')
    return render_template('job_add.html', titile='Добавление новости', form=form)


@app.route('/job_change/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_job(id):
    form = AddJobForm()
    if request.method == 'GET':
        db_sess = db_session.create_session()
        job = db_sess.query(Jobs).filter(Jobs.id == id).first()
        if current_user.id == 1 or current_user == job.leader_user:
            form.team_leader.data = job.team_leader
            form.job.data = job.job
            form.work_size.data = job.work_size
            form.collaborators.data = job.collaborators
            form.start_date.data = job.start_date
            form.end_date.data = job.end_date
            form.is_finished.data = job.is_finished
            form.categories.data = job.categories
            return render_template('job_add.html', form=form, title='Редактирование работ')
        else:
            return ("""<h1>У вас нет прав на редактирование данной новости</h1>
                    <a href='/'>Главная страница</a>""")
    # if request.method == 'POST':
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        job = db_sess.query(Jobs).filter(Jobs.id == id).first()
        job.team_leader = form.team_leader.data
        job.job = form.job.data
        job.work_size = form.work_size.data
        job.collaborators = form.collaborators.data
        job.start_date = form.start_date.data
        job.end_date = form.end_date.data
        job.is_finished = form.is_finished.data
        job.categories = form.categories.data
        db_sess.commit()
        return redirect('/')
    # else:
    #     abort(404)
    # return 'qwe'
    return redirect('/')


@app.route('/job_delete/<int:id>')
def job_delete(id):
    db_sess = db_session.create_session()
    job = db_sess.query(Jobs).filter(Jobs.id == id).first()
    if job:
        db_sess.delete(job)
        db_sess.commit()
    else:
        abort(404)
    db_sess.close()
    return redirect('/')


@app.route('/')
def jobs():
    db_sess = db_session.create_session()
    jobs = db_sess.query(Jobs).all()
    rend = render_template('jobs.html', jobs=jobs)
    db_sess.close()
    return rend


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if form.password.data != form.password_again.data:
            return render_template('register.html', title='Регистрация', form=form, message='Пароли не совпадают')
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
        return redirect('/login')
    return render_template('register.html', title='Регистрация', form=form)


@app.route('/departments')
def departments():
    db_sess = db_session.create_session()
    departments = db_sess.query(Department).all()
    render = render_template('departments.html', departments=departments)
    db_sess.close()
    return render


@app.route('/add_department', methods=['GET', 'POST'])
def add_department():
    form = DepartmentsForm()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        dep = Department()
        dep.title = form.title.data
        dep.cheif = form.cheif.data
        dep.members = form.members.data
        dep.email = form.email.data
        db_sess.add(dep)
        db_sess.commit()
        db_sess.close()
        return redirect('/departments')
    else:
        return render_template('add_department.html', form=form)


@app.route('/change_dep/<int:id>', methods=["GET", 'POST'])
def change_dep(id):
    form = DepartmentsForm()
    if request.method == 'GET':
        db_sess = db_session.create_session()
        dep = db_sess.query(Department).filter(Department.id == id).first()
        form.title.data = dep.title
        form.cheif.data = dep.cheif
        form.members.data = dep.members
        form.email.data = dep.email
        rend = render_template('add_department.html', form=form)
        db_sess.close()
        return rend
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        dep = db_sess.query(Department).filter(Department.id == id).first()
        dep.title = form.title.data
        dep.cheif = form.cheif.data
        dep.members = form.members.data
        dep.email = form.email.data
        db_sess.commit()
        db_sess.close()
    return redirect('/departments')


@app.route('/delete_dep/<int:id>')
def delete_dep(id):
    db_sess = db_session.create_session()
    dep = db_sess.query(Department).filter(Department.id == id).first()
    db_sess.delete(dep)
    db_sess.commit()
    db_sess.close()
    return redirect('/departments')


def main():
    app.register_blueprint(jobs_api.blueprint)
    app.run(port=8080, host='0.0.0.0')


if __name__ == '__main__':
    db_session.global_init(f'db/mars_explorer.db')
    main()
