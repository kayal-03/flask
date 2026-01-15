from flask import Flask, redirect, render_template, request, url_for, flash
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, RadioField, PasswordField, EmailField, SubmitField, validators,ValidationError,TextAreaField
import re

def only_alphabets(form, field):
    if not field.data.isalpha():
        raise ValidationError("Name should contain only alphabets.")
def password_rules(form, field):
    pwd = field.data
    if len(pwd) != 4:
        raise ValidationError("Password must be exactly 4 characters long.")
    if not re.search(r"[A-Z]", pwd):
        raise ValidationError("Password must contain at least one uppercase letter.")
    
    if not re.search(r"[a-z]", pwd):
        raise ValidationError("Password must contain at least one lowercase letter.")
    
    if not re.search(r"[0-9]", pwd):
        raise ValidationError("Password must contain at least one number.")
    
    if not re.search(r"[\W_]", pwd):  # special character
        raise ValidationError("Password must contain at least one special character.")

class ContactForm(FlaskForm):
    name = StringField("Name", [
        validators.DataRequired(message="Please enter your name."),
        validators.Length(min=5, max=15, message="Name must be 5 to 15 characters."),
        only_alphabets
    ])

    email = EmailField("Email", [
        validators.DataRequired(message="Please enter your email."),
        validators.Email(message="Invalid email format.")
    ])

    password = PasswordField("Password", [
        validators.DataRequired(message="Please enter a password."),
        password_rules   # our user-defined validator
    ])

    message = TextAreaField("Message", [
        validators.DataRequired(message="Please enter your message.")
    ])

    submit = SubmitField("Submit")

app = Flask(__name__)
app.config['SECRET_KEY'] = 'formvalidation#123'

class Reg_form(FlaskForm):
    user_name = StringField('Name', validators=[validators.DataRequired(), validators.Length(min=7, max=13)])
    age = IntegerField('Age', validators=[validators.DataRequired(), validators.NumberRange(min=18, max=30)])
    gmail = EmailField('Gmail', validators=[validators.DataRequired(), validators.Email()])
    password = PasswordField('Password', validators=[validators.DataRequired(), validators.Length(min=4, max=8)])
    gender = RadioField('Gender', choices=[('Male', 'Male'), ('Female', 'Female'),], validators=[validators.DataRequired()])
    submit = SubmitField('Save')

app = Flask(__name__)
app.config["SECRET_KEY"] = "secret"

@app.route("/", methods=["GET", "POST"])
def contact():
    form=ContactForm()
    if form.validate_on_submit():
        return "Form submitted successfully!"
    return render_template("in.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)                                                                                                                                                    
    
    
    
    