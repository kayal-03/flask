from wsgiref.validate import validator
from flask import Flask, redirect,render_template,request,flash, url_for
from flask_wtf import FlaskForm
from wtforms import EmailField, IntegerField, PasswordField, StringField, SubmitField,validators
app = Flask(__name__)
app.config['SECRET_KEY'] = 'formvalidation#123'

class Reg_form(FlaskForm):
            
    user_name = StringField ('User_name',[validators.DataRequired(),validators.Length(min=5,max=10)])
    age = IntegerField ('Age',[validators.DataRequired(),validators.NumberRange(min=18,max=50)])
    gmail = EmailField('Gmail',[validators.DataRequired(),validators.Email()])
    password = PasswordField('Password',[validators.DataRequired(),validators.Length(min=4,max=8)])
    submit = SubmitField('save')

@app.route('/',methods=['GET','POST'])
def page():
    form = Reg_form()
    if form.validate_on_submit():
        return redirect(url_for('success'))
    return render_template('main.html',form=form)

@app.route('/success')
def success():
    return 'data save successfully.'



@app.route('/',methods=['GET','POST'])
def page():
    form = Reg_form()
    if form.validate_on_submit():
       return redirect(url_for('success'))
    return render_template('main.html',form=form)

@app.route('/success')
def success():
    return 'data save successfully.'



if (__name__ == '_main_'):
    app.run(debug=True)
