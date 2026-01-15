
from flask import Flask,render_template,redirect,url_for
from flask_wtf import FlaskForm
from sqlalchemy import create_engine, MetaData, Table, Column, String, Integer
from wtforms import StringField,IntegerField,SubmitField,validators
from sqlalchemy.orm import sessionmaker


db_url = 'mysql+mysqldb://root:kayal2803@localhost:3306/fun'
engine=create_engine(db_url)
meta=MetaData()
user_table=Table('emp_table',meta,Column('emp_id',Integer,primary_key=True),
           Column('emp_name',String(30)),
           Column('salary',Integer))
meta.create_all(engine)
print('table createrd successfully')

app = Flask(__name__)
app.config['SECRET_KEY']='POUasI@324'
class Employe_form(FlaskForm):
    emp_name=StringField('emp_name',[validators.DataRequired(),validators.Length(min=5,max=10)])
    salary=IntegerField('salary',[validators.DataRequired(),validators.NumberRange(min=4000)])
    submit=SubmitField('submit')
    
Session=sessionmaker(bind=engine)

@app.route('/',methods=['GET','POST'])
def employe_fun():
    form=Employe_form()
    if form.validate_on_submit():
        name=form.emp_name.data
        salary =form.salary.data
        row={'emp_name':name,'salary':salary}
        try:
            session=Session()
            ins=user_table.insert().values(row)
            session.execute(ins)
            session.commit()
        except Exception as err:
            session.rollback()
            print('f rollback because error:{err}')
        finally:
            print('done')
            return redirect(url_for('employe_fun'))
    return render_template('index.html',form=form)

@app.route('/view_page')
def view_page():
    session=Session()
    result=session.execute(user_table.select())
    value=result.fetchall()
    return render_template('success.html',data=value)


if(__name__ == "__main__"):
    app.run(debug=True)
