from flask import Flask, flash, redirect, render_template
from wrapper import login_required ,not_logged_in_required
app = Flask(__name__)

@app.route('/')
@not_logged_in_required
def index():
    return render_template("index.html")

# signup page #
@app.route('/signuppage')
@not_logged_in_required
def signuppage():
    return render_template("signup.html")

# login page #
@app.route('/loginpage')
@not_logged_in_required
def loginpage():
    return render_template("login.html")

# User page #
@app.route('/userpage')
@login_required
def userpage():
    return render_template("user.html")

# Delete user page
@app.route('/deletepage')
@login_required
def deletepage():
    return render_template("delete.html")

# products #
@app.route('/productspage')
@login_required
def productspage():
    return render_template("products.html")

@app.route('/searchpage')
@login_required
def searchpage():
    return render_template("search.html")


# Cart page #
@app.route('/cartpage')
@login_required
def cartpage():
    return render_template("cart.html")


if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
