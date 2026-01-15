# from flask import Flask,redirect,url_for, render_template,request,flash
#  app=Flask(__name__)
#  app.config['SECRET_KEY']='flash123'

# @app.route('/')
# def hii():
#     return 'hii flask'

# @app.route('/hlo')

# def helo():
#     return 'helo welcome to flask'


# @app.route('/with_para/<i>')
# def with_para(i):
#     print(f'name:{i}')
#     return f'language name:{i}'

# @app.route('/yes')
# def yes():
#     return f'properly redirected'

# @app.route('/no')
# def no():
#     return f' invalid statement(no)'


# @app.route('/re_fun/<dd>')
# def re_fun(dd):
#     if dd=='yes':
#         return redirect(url_for('yes'))
#     else:
#          return redirect(url_for('no'))
    
# @app.route('/new')
# def new():
#     return render_template('main.html')

# @app.route('/ro')
# def main():
#     user_name='python'
#     a=['java','c++','python','c#']
#     age=22
#     return render_template('main.html',user_name=user_name,a=a,age=age)

# @app.route ('/oo',methods=['GET'])
# def s():
#     # print(f' request :{request}')
#     # print(f' request url:{request.url}')
#     # print(f' request:{request.url_root}')
#     # print(f'request rule:{request.url_rule}')
#     name = request.args.get('name')
#     age = request.args.get('age')
#     gmail=request.args.get('gmail')
#     print(f'name:{name} age:{age} gmail:{gmail}')
#     return render_template('main.html')

# @app.route('/kk',methods=['GET'])
# def aa():
#     name=request.args.get('name')
#     age=request.args.get('a')
#     gmail=request.args.get('gmail')
#     password = request.args.get('password')

#     person = f' name : {name}, age :{age}, gamil :{gmail}, password :{password} '
#     print(person)

#     return render_template('main.html')

# @app.route('/',methods=['GET','POST'])
# def yy():
#     if request.method=='post':
     
#          password=request.form.get('password')
#          print(password)
#          print('type'(password))
#          if password == '12345':
#              flash("data is valid")
#          else:
#              flash("data is invalid")
#     return render_template('main.html')


# app.config['SECRET_KEY']='QWE123'

# @app.route('/',methods=['GET','POST'])
# def yy():
#     if request.method=='POST':
     
#          password=request.form.get('password')
#          print(password)
#          if password == '12345':
#              flash("data is valid")
#          else:
#              flash("data is invalid")
#     return render_template('main.html')





# if (__name__ == '__main__'):
#     app.run(debug=True)




# # from flask import Flask,render_template,redirect,url_for,request,session
# # app = Flask(__name__)
# # app.config['SECRET_KEY'] = 'session@123'

# # @app.route('/',methods=['GET','POST'])
# # def main():
# #     if request.method == 'POST':
# #         user_name = request.form.get('user_name')
# #         session['user_data'] = user_name
# #         return redirect(url_for('get_session'))
# #     return render_template('in.html')

# # @app.route('/get_session')
# # def get_session():
# #     if 'user_data' in session:
# #         return f'loggined as {session["user_data"]}'
# #     return 'your not loggined.'


# # @app.route('/logout')
# # def logout():
# #     session.pop('user_data',None)
# #     return redirect('/get_session')

# # if (__name__== "__main__"):
# #     app.run(debug=True)


# # @app.route('/', methods=['GET', 'POST'])
# # def page():
# #     form = Reg_form()
# #     if form.validate_on_submit():
# #         password = form.password.data
# #         print(type(password))
# #         if password == "09876":
# #             flash('You have successfully logged in')
# #             return redirect(url_for('success', user_name=form.user_name.data,
# #                                     age=form.age.data,
# #                                     gmail=form.gmail.data,
# #                                     # password=form.password.data,
# #                                     gender=form.gender.data))
# #         else:
# #             flash('Invalid Password. Please try again')
# #     return render_template('success.html', form=form)

# # @app.route('/success')
# # def success():
# #     user_name = request.args.get('user_name')
# #     age = request.args.get('age')
# #     gmail = request.args.get('gmail')
# #     # password = request.args.get('password')
# #     gender = request.args.get('gender')
# #     details = f'user name: {user_name}, age: {age}, gmail: {gmail}, gender: {gender}'
# #     return render_template("in.html", d=details)

# # if __name__ == '__main__':
# #     app.run(debug=True)


