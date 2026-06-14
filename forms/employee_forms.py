from flask_wtf import FlaskForm
from wtforms import DateField, DecimalField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Regexp


class EmployeeForm(FlaskForm):
    first_name = StringField("First Name", validators=[DataRequired(), Length(max=80)])
    last_name = StringField("Last Name", validators=[DataRequired(), Length(max=80)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    phone_number = StringField(
        "Phone Number",
        validators=[
            DataRequired(),
            Length(min=7, max=20),
            Regexp(r"^[0-9+\-\s()]+$", message="Use a valid phone number."),
        ],
    )
    department = StringField("Department", validators=[DataRequired(), Length(max=80)])
    designation = StringField("Designation", validators=[DataRequired(), Length(max=100)])
    date_of_joining = DateField("Date of Joining", validators=[DataRequired()])
    salary = DecimalField(
        "Salary", validators=[DataRequired(), NumberRange(min=0)], places=2
    )
    status = SelectField("Status", choices=[("Active", "Active"), ("Inactive", "Inactive")])
    submit = SubmitField("Save Employee")
