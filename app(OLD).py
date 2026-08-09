""" SIMPLE FLASK APP
from flask import Flask

app = Flask(__name__)

@app.route('/', methods=['GET'])

def welcome():
    return "Welcome to Wholly Roasters!"

@app.route('/about', methods=['GET'])

def about():
    return "This is the 'About Us' page."
"""

from flask import Flask, render_template, request
from forms import RegistrationForm # type: ignore
from flask_sqlalchemy import SQLAlchemy

# UPDATED FLASK APP
app = Flask(__name__)
app.config['SECRET_KEY']='gs9df3nkj'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), index=True, unique=True)
    password = db.Column(db.String(128))

    def __repr__(self):
        return f'User {self.username}'

with app.app_context():
    db.create_all()
##    user1 = User(username = "coffeeaddict", password = "1234")
##    db.session.add(user1)
##    db.session.commit()


@app.route("/", methods=['GET'])
def welcome():
    return render_template("home.html", name="Toph")
@app.route("/about", methods=['GET'])
def about():
    return render_template("about.html")
# CODING CHALLENGE - CREATE /SHOP PAGE REFERENCING LAYOUT.HTML & DISPLAYS AN UNORDERED LIST
@app.route("/shop", methods=['GET'])
def shop():
    brews = ["12oz Vanilla", "16oz Cinnamon", "1000oz Cocoa"]
    return render_template("shop.html", brews=brews)

# FOPMZ AND ERROR HANDLING
""" REGISTRATION USING IF TO CHECK CONDITIONS
@app.route("/register", methods=['GET', 'POST'])
def register():
    errors = []
    message = ""
    if request.method == 'POST':
        username = request.form["uname"]
        password = request.form["pword"]
        confirm = request.form["confirm"]
        if len(username) < 4:
            errors.append("Username must be greater than 3 characters!")
        if not password:
            errors.append("Password can't be blank!")
        if not confirm:
            errors.append("Password confirm cannot be blank!")
        if password and confirm and password != confirm:
            errors.append("Passwords don't match!")
        if errors:
            message = "Registration failed! See errors below:"
        else:
            message = f"Successfully registered {username}!"
    return render_template("register.html", message=message, errors=errors)
"""
# REGISTRATION USING THE WTFORMS LIBRARY
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""

    form = RegistrationForm()

    if request.method == "POST":
        if form.validate_on_submit():
            username = form.data["uname"]
            password = form.data["pword"]
            confirm = form.data["confirm"]
            user_match = User.query.filter_by(username=username).first()
            if user_match:
                 message = "User already exists!"
                 return render_template("register.html", message=message,form=form)
            us = User(
                username=username,
                password=password)
            db.session.add(us)
            db.session.comit()
            message = f"Successfully registered {username}!"
        else:
            message = "Registration failed."

    return render_template("register.html", message=message, form=form)