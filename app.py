from flask import Flask, redirect, url_for, render_template, request
from database.database_mysql import MySqlDatabase
from database.user_dao import UserDao, User
from database.exceptions import DatabaseConnectionError

# Jinja2 template engine notes (processes HTML pages for dynamic display)
#
# tag used in HTML page for conditions, for loops
# {% for value in dictionary.values(): %}
#
# tag used for expressions
# {{ user.userId }} 
#
# tag used for comments
# {# Comment goes here #}

# if the folder names don't match these defaults, they must be specified here
# template_folder = templates -- HTML pages to be processed and then served to users
# static_folder = static -- static objects like pictures, CSS sheets
app = Flask(__name__, static_folder="staticFiles")
user = None
database = MySqlDatabase()

# try:
#     database.testConnection()
# except DatabaseConnectionError as e:
#     # catch connection error and handle, or exit, however we end up doing that
#     # can this be used outside of a View function? the @app.route() decorator makes that function a View
#     redirect(render_template("login.html", notification="No database connection"))

userDao = UserDao(database)


@app.route("/")
def main():
    if user is None:
        return render_template("login.html")
    else:
        return render_template("landing.html", user=user)
    
    
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        userId = request.form["loginId"]
        userPassword = request.form["loginPassword"]
        if userDao.canLogin(userId, userPassword):
            user = userDao.readIdFromDatabase(userId)
            return render_template("landing.html", user=user)
        else:
            return render_template("login.html", notification="Invalid login credentials")


if __name__ == "__main__":
    app.run(debug=True)
