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

class ShippingInfo(db.Model):
    ship_id = db.Column(
        db.Integer,
        primary_key=True)
    full_name = db.Column(db.String(50))
    address = db.Column(db.String(50))
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"))

    def __repr__(self):
    	return f"{self.full_name}'s address is {self.address}."

with app.app_context():
    db.create_all()
    ShippingInfo.query.delete()
    ship1 = ShippingInfo(full_name="Claudia Reyes", address="Amsterdam 210, CDMX, Mexico", user_id=2)

    ship2 = ShippingInfo(full_name="Roy Latte", address="Beau St, Bath BA1 1QY, UK", user_id=1)

    db.session.add(ship1)
    db.session.add(ship2)
    db.session.commit()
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
            db.session.commit()
            message = f"Successfully registered {username}!"
        else:
            message = "Registration failed."

    return render_template("register.html", message=message, form=form)

@app.route("/admin", methods=["GET"])
def admin():
    users = User.query.all()
    shippers = ShippingInfo.query.all()
    return render_template("admin.html", users=users, shippers=shippers)