from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, TextAreaField, SubmitField, EmailField, BooleanField, DateField
from wtforms.fields.numeric import IntegerField
from wtforms.validators import DataRequired


class DepartmentsForm(FlaskForm):
    title = StringField('Название департамента', validators=[DataRequired()])
    cheif = IntegerField('ID ответственного', validators=[DataRequired()])
    members = StringField("Список участников")
    email = EmailField("Email департамента")
    submit = SubmitField("Добавить департамент")