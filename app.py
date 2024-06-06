from flask import Flask, jsonify, redirect, url_for, render_template, request, session, make_response, Response
from flask_session import Session
import datetime

#from database.database_mysql import MySqlDatabase
from database.attribute_validator import AttributeValidator
from database.database_mock import MockDatabase
from database.user import User
from database.record import Record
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

database = MockDatabase()
unallowedCharacters = ["/", ";"]


@app.route("/")
def main():
    adminNavigationOptions = database.readAdminNavigationOptions()
    inventoryTypes = database.readInventoryTypes()
    return render_template("add_inventory.html", inventoryTypes=inventoryTypes, adminNavigationOptions=adminNavigationOptions)

    # DISABLED WHILE DEVELOPING CRITICAL PATH
    # if "user" not in session:
    #     return render_template("login.html")
    # else:
    #     return redirect("/dashboard")


@app.route("/get/inventory_type_attributes", methods=["POST"])
def getInventoryTypeAttributes():
    if request.method == "POST":
        data = request.get_json()
        inventoryType = data.get("inventoryType")

        # get inventory type attributes
        if inventoryType:
            return jsonify(database.readInventoryTypeAttributes(inventoryType))
        else:
            raise Exception("No inventory type was selected to retrieve its attributes")


@app.route("/add/book", methods=["GET", "POST"])
def addBook():
    # convert JSON to InventoryItemAttributes

    # validate

    # if validation errors, return to page and populate page's fields, report errors

    # if no errors, create inventory item in database

    # return to same page, empty the fields, report success

    ...


@app.route("/add/device", methods=["GET", "POST"])
def addDevice():
    ...


@app.route("/add/io_cable", methods=["GET", "POST"])
def addIO_Cable():
    ...


@app.route("/add/equipment", methods=["GET", "POST"])
def addEquipment():
    ...


@app.route("/login", methods=["GET", "POST"])
def login():
    if not databaseIsConnected():
        return redirect("/")

    if request.method == "POST":
        # safe way to get a variable from HTML page (does not return an exception if the key doesn't exist)
        userId = request.form.get("loginId")
        # userId = request.form["loginId"]  -- unsafe way to access a variable
        
        userPassword = request.form.get("loginPassword")
        notification = None

        # gatekeepers
        if not userId or not userPassword:
            notification = "Missing username or password"
        elif not inputIsSanitary(userId, 6):
            notification = f"Username max length is 6 characters, and the following characters are unallowed: {unallowedCharacters}"
        elif not inputIsSanitary(userPassword, 20):
            notification = f"Password max length is 20 characters, and the following characters are unallowed: {unallowedCharacters}"
        elif not database.isValidLogin(userId, userPassword):
            notification = "Invalid login credentials"
        
        if notification:
            return render_template("login.html", notification=notification)
        
        # if we made it past the gatekeepers, do work
        user = database.readUserAbc(userId)
        session["user"] = user
        return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return render_template("login.html")
    user: User = session["user"]
        
    if databaseIsConnected():
        session["listOfUserRecords"] = database.readCurrentRecordsOfUser(user)

        if user.isAdmin:
            session["listOfOverdueRecords"] = database.readAllOverdue()
            session["listOfAlmostOverdueRecords"] = database.readOverdueInNumDays(5)
    else:
        if "listOfUserRecords" not in session:
            session["listOfUserRecords"] = []

            # sort into descending order
            # records should include the name, what it is (book, device, etc.), when it was checked out,
            #   and how many days remain on the checkout
            # if a record is overdue, the days it has been overdue is displayed instead

        if user.isAdmin:
            if "listOfOverdueRecords" not in session:
                session["listOfOverdueRecords"] = []
            if "listOfAlmostOverdueRecords" not in session:
                session["listOfAlmostOverdueRecords"] = []
            # pull all overdue checkouts, then all checkouts that expire in the next... week? 3 days?
            # display records in page, oldest at the top
    
    response = make_response(render_template("landing.html",
        user=user,
        listOfUserRecords=session.get("listOfUserRecords"),
        listOfOverdueRecords=session.get("listOfOverdueRecords"),
        listOfAlmostOverdueRecords=session.get("listOfAlmostOverdueRecords")
    ))
    disableCaching(response)
    return response


# search through the entire inventory
@app.route("/inventory")
def inventory():
    
    # don't forget to disable caching
    pass


# view a specific item in the inventory
@app.route("/item/<inventorySerial>")
def viewItem(inventorySerial):
    return inventorySerial

@app.route("/admin")
def admin():
    if "user" not in session: 
        return render_template("login.html")
    
    user: User = session["user"]
    if not user.isAdmin:
        return redirect("/")

    adminSubPage = request.args.get("adminSubPage", default="checkInInventory")
    # use different buttons for showing all users, all inventory, etc.
    # records will be the only thing that an admin can't delete

    response = make_response(render_template("admin.html", adminSubPage=adminSubPage))
    disableCaching(response)
    return response


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

##### FUNCTIONS #####

def databaseIsConnected() -> bool:
    if database.isConnected():
        return True
    else:
        session["notification"] = "No database connection"
        return False

def inputIsSanitary(input: str, maxLength: int):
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

def disableCaching(response: Response):
    """
    Prevents the caching of a response to a client (meaning the end user's page won't cache, which
    should be used on sensitive areas of the application that require authentication).
    """

    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"  # HTTP 1.1
    response.headers["Pragma"] = "no-cache"  # HTTP 1.0
    response.headers["Expires"] = "0"  # proxies



if __name__ == "__main__":
    app.run(debug=True)


class UnsanitaryInputError(Exception):
    pass