from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, TextAreaField, SubmitField, EmailField, BooleanField, DateField
from wtforms.fields.numeric import IntegerField
from wtforms.validators import DataRequired


class AddJobForm(FlaskForm):
    team_leader = IntegerField('ID Тимлида', validators=[DataRequired()])
    job = StringField('Описание работы')
    work_size = IntegerField('Количество часов, необходимых на выполнение')
    collaborators = StringField("ID участников через запятую и пробел")
    start_date = DateField("Дата начала")
    end_date = DateField("Дата окончания")
    categories = IntegerField("ID категории")
    is_finished = BooleanField("Работа окончена?")
    submit = SubmitField("Добавить работу")
