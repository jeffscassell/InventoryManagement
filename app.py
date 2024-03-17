from flask import Flask, redirect, url_for, render_template, request, session, make_response, Response
from flask_session import Session
import datetime

from database.database_mysql import MySqlDatabase
from database.user_dao import UserDao, User
from database.record_dao import RecordDao, Record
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
app = Flask("LabInventory", static_folder="staticFiles")

# flask_session
# performs server-side session management (Flask's built-in session management goes into client side)
# ref: https://flask-session.readthedocs.io/en/latest/
SESSION_TYPE = "filesystem"  # slow because it stores on disk rather than memory, but no setup/server
PERMANENT_SESSION_LIFETIME = 1800  # sessions last 30 minutes, or 1,800 seconds

app.config.from_object(__name__)  # reads the above variables into the app's config from this file
Session(app)  # attach the session settings to the running flask application

database = MySqlDatabase()
userDao = UserDao(database)
recordDao = RecordDao(database)
unallowedCharacters = ["/", ";"]


@app.route("/")
def main():
    try:
        database.testConnection()
    except DatabaseConnectionError:
        # catch connection error and handle, or exit, however we end up doing that
        # can this be used outside of a View function? the @app.route() decorator makes that function a View
        return render_template("login.html", notification="No database connection")

    if "user" not in session:
        return render_template("login.html")
    else:
        return redirect("/dashboard")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # safe way to get a variable from HTML page (does not return an exception if the key doesn't exist)
        userId = request.form.get("loginId")
        # userId = request.form["loginId"]  -- unsafe way to access a variable
        
        userPassword = request.form.get("loginPassword")
        notification = None

        # gatekeepers
        if userId is None or userPassword is None:
            notification = "Missing username or password"
        elif not __inputIsSanitary(userId, 6):
            notification = f"Username max length is 6 characters, and the following characters are unallowed: {unallowedCharacters}"
        elif not __inputIsSanitary(userPassword, 20):
            notification = f"Password max length is 20 characters, and the following characters are unallowed: {unallowedCharacters}"
        elif not userDao.canLogin(userId, userPassword):
            notification = "Invalid login credentials"
        
        if notification != None:
            return render_template("login.html", notification=notification)
        
        # if we made it past the gatekeepers, do work
        user = userDao.getUserFromId(userId)
        session["user"] = user
        return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return render_template("login.html")
    
    user: User = session["user"]
    listOfUserRecords = []
    listOfOverdueRecords = []
    listOfAlmostOverdueRecords = []

    if user.isAdmin:
        listOfUserRecords = recordDao.readUserCurrentRecords(user)
        listOfOverdueRecords = recordDao.readOverdue()
        listOfAlmostOverdueRecords = recordDao.readOverdueInNumDays(3)
        # pull all overdue checkouts, then all checkouts that expire in the next... week? 3 days?
        # display records in page, oldest at the top

    else:  # regular user
        listOfUserRecords = recordDao.readUserCurrentRecords(user)
        # sort into descending order
        # records should include the name, what it is (book, device, etc.), when it was checked out,
        #   and how many days remain on the checkout
        # if a record is overdue, the days it has been overdue is displayed instead

    response = make_response(render_template("landing.html",
        user=user,
        listOfUserRecords=listOfUserRecords,
        listOfOverdueRecords=listOfOverdueRecords,
        listOfAlmostOverdueRecords=listOfAlmostOverdueRecords
    ))
    __disableCaching(response)
    return response


@app.route("/inventory")
def inventory():
    
    # don't forget to disable caching
    pass


@app.route("/admin")
def admin():
    if "user" not in session: 
        return render_template("login.html")
    
    user: User = session["user"]
    if not user.isAdmin:
        return redirect("/dashboard")

    # use different buttons for showing all users, all inventory, etc.
    # records will be the only thing that an admin can't delete

    response = make_response(render_template("admin.html"))
    __disableCaching(response)
    return response


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


def __inputIsSanitary(input: str, maxLength: int):
    """
    Checks the passed string for adherence to whatever limitations we impose (6 characters
    in the username, etc.)
    """

    if len(input) > maxLength:
        return False
    for character in unallowedCharacters:
        if character in input:
            return False
        
    return True


def __disableCaching(response: Response):
    """
    Prevents the caching of a response to a client (meaning the end user's page won't cache, which
    should be used on sensitive areas of the application that require authentication).
    """

    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"  # HTTP 1.1
    response.headers["Pragma"] = "no-cache"  # HTTP 1.0
    response.headers["Expires"] = "0"  # proxies


if __name__ == "__main__":
    app.run(debug=True)
