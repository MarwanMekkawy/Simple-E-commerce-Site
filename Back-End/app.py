import os
import re
from init_db import ensure_db_created,open_db_connection
from flask import Flask, flash, redirect, render_template, request, session,jsonify
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from flask_cors import CORS

# Configure application
app = Flask(__name__)

CORS(app, supports_credentials=True, resources={r"/*": {"origins": "*"}})

# --- Ensure DB exists before running ---
ensure_db_created()

# Configure session to use filesystem (instead of signed cookies)
app.config["SECRET_KEY"] = "secretkey"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"

Session(app)

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


# check if user logged or not
@app.route("/check")
def check():
    if "user_id" in session:
        return jsonify({"logged_in": True, "user_id": session["user_id"],"user_name":session["username"]}), 200

    return jsonify({"logged_in": False, "message": "User not logged in"}), 200

# signup endpoint #
@app.route("/signup", methods=["POST"])
def signup():

    if session.get("user_id"):
        return jsonify({"message": "User already logged in"}), 400

    username = request.form.get("username")
    email = request.form.get("email")
    password = request.form.get("password")
    confirmation = request.form.get("confirmation")

    # Regex #
    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    username_pattern = r"^[A-Za-z0-9_]{3,20}$"
    password_pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

    if not all([username, email, password, confirmation]):
        return jsonify({"message": "All fields are required"}), 400

    if password != confirmation:
        return jsonify({"message": "Passwords must match"}), 400

    errors = []

    if len(username) > 8 or len(username) < 3:
        errors.append({"username": "Username must be between 3 and 8 characters"})

    if re.match(username_pattern, username) is None:
        errors.append({"username": "Username must contain [letters, digits, underscores] only"})

    if not re.match(email_pattern, email):
        errors.append({"email": "Invalid email format"})

    if len(password) < 8:
        errors.append({"password": "Password must be at least 8 characters"})

    if re.match(password_pattern, password) is None:
        errors.append({"password": "Password must contain [upper, lower, digit, and special symbol]"})

    if len(errors) > 0:
        return jsonify({"errors": errors}), 400

    # check if username or email are used #
    conn = open_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    existing_username = cursor.fetchone()

    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    existing_email = cursor.fetchone()

    if existing_username:
        conn.close()
        return jsonify({"message": "Username already in use"}), 400
    if existing_email:
        conn.close()
        return jsonify({"message": "Email already in use"}), 400

    # making a new user #
    hashed_password = generate_password_hash(password)
    cursor.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (username, email, hashed_password)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "User created successfully"}), 201

@app.route("/login", methods=["POST"])
def login():

    if session.get("user_id") :
        return jsonify({"message": "User already logged in"}),400

    username = request.form.get("username")
    password = request.form.get("password")

    if not all([username, password]):
        return jsonify({"message":"all fields are required"}),400

    conn=open_db_connection()
    cursor = conn.cursor()
    cursor.execute("select * from users where username=?",(username,))
    row=cursor.fetchone()

    if row is None:
        conn.close()
        return jsonify({"message":"User not found"}), 404

    if not check_password_hash(row["password"], password):
        conn.close()
        return jsonify({"message": "Incorrect password"}), 401

    # Forget any user_id
    session.clear()
    # create new cookie
    session["user_id"] = row["id"]
    session["username"] = row["username"]
    conn.close()
    return jsonify({"message": "Login successful","user_id":row["id"], "user_name":row["username"]}), 200

@app.route("/edit/username", methods=["PUT"]) #######
def edit_name():
# check if user is logged #
    if "username" not in session:
        return jsonify({"message": "User not logged in"}), 401

    new_name = request.json.get("new_name")
    old_name = session.get("username")
    password = request.json.get("password")

    if not all([new_name, old_name, password]) :
        return jsonify({"message": "all fields are required"}),400

    if new_name == old_name:
        return jsonify({"message": "new name cant be the old name"}), 400

    conn = open_db_connection()
    cursor = conn.cursor()
    existing_user=cursor.execute("select * from users where username=?",(new_name,)).fetchone()
    current_user=cursor.execute("select * from users where username=?",(old_name,)).fetchone()

    if existing_user:
        conn.close()
        return jsonify({"message": "Username already in use"}), 400


    if not check_password_hash(current_user["password"],password):
        conn.close()
        return jsonify({"message": "Incorrect password"}), 401

    cursor.execute("update users set username=? where username=?", (new_name,old_name))
    conn.commit()
    conn.close()
    # update session #
    session["username"] = new_name
    return jsonify({"message": "Username updated successfully"}), 200

@app.route("/edit/email", methods=["PUT"])
def edit_email():
    if not session.get("user_id"):
        return jsonify({"message": "please log in first"}), 401

    new_email = request.json.get("new_email")
    password = request.json.get("password")

    # Regex #
    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"


    if not all([new_email, password]):
        return jsonify({"message": "all fields are required"}), 400

    if not re.match(email_pattern, new_email):
        return jsonify({"email": "Invalid email format"})

    conn = open_db_connection()
    cursor = conn.cursor()

    old_user = cursor.execute("select * from users where username=?",(session.get("username"),)).fetchone()
    old_email = old_user["email"]

    if new_email == old_email:
        conn.close()
        return jsonify({"message": "new Email and old Email cant be same"}), 400

    if not check_password_hash(old_user["password"], password):
        conn.close()
        return jsonify({"message": "Incorrect password"}), 401

    existing_user = cursor.execute("select * from users where email=?",(new_email,)).fetchone()
    if existing_user:
        conn.close()
        return jsonify({"message": "Email already in use"}), 400

    cursor.execute("update users set email=? where username=?",(new_email, session.get("username")))
    conn.commit()
    conn.close()
    return jsonify({"message": "Email updated successfully"}), 200

@app.route("/edit/password", methods=["PUT"])
def edit_password():
    if not session.get("user_id") :
        return jsonify({"message": "please log in first"}), 401

    old_password = request.json.get("old_password")
    new_password = request.json.get("new_password")
    confirm_password = request.json.get("confirm_password")

    # Regex #
    password_pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

    if not all([old_password, new_password, confirm_password]):
        return jsonify({"message": "all fields are required"}), 400

    if len(new_password) < 8:
        return jsonify({"message": "Password must be at least 8 characters"}),400

    if not re.match(password_pattern, new_password):
        return jsonify({"message": "Password must contain [upper, lower, digit, and special symbol]"}), 400

    conn = open_db_connection()
    cursor = conn.cursor()
    user_info=cursor.execute("select * from users where id=?",(session.get("user_id"),)).fetchone()

    if not check_password_hash(user_info["password"], old_password):
        conn.close()
        return jsonify({"message": "Incorrect password"}), 401

    if new_password != confirm_password:
        conn.close()
        return jsonify({"message": "passwords do not match"}), 401

    new_hashed_password = generate_password_hash(new_password)
    cursor.execute("update users set password=? where id=?",(new_hashed_password, session.get("user_id")))
    conn.commit()
    conn.close()
    return jsonify({"message": "Password updated successfully"}), 200

@app.route("/delete", methods=["DELETE"])
def delete():
    # check if user is logged #
    if not session.get("user_id") :
        return jsonify({"message": "please log in first"}),401

    conn=open_db_connection()
    cursor = conn.cursor()
    cursor.execute("delete from users where username=?",(session["username"],))
    conn.commit()
    conn.close()
    session.clear()
    return jsonify({"message":"User Deleted successfully"}), 200

@app.route("/logout")
def logout():

    if not session.get("user_id"):
        return jsonify({"message": "not logged in"}), 400

    session.clear()
    return jsonify({"message": "Logged out"}), 200


# Products End-points #
@app.route("/products")
def products():
    if not session.get("user_id") :
        return jsonify({"message": "please log in first"}), 401

    conn = open_db_connection()
    cursor = conn.cursor()
    cursor.execute("select * from products")
    rows=cursor.fetchall()
    conn.close()
    return jsonify({"products":[dict(r) for r in rows]}), 200

@app.route("/product/<string:product_name>")
def product(product_name):
    if not session.get("user_id"):
        return jsonify({"message": "please log in first"}), 401

    conn = open_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE LOWER(name) LIKE LOWER(?)", (f"%{product_name}%",))
    items = cursor.fetchall()
    conn.close()

    if not items:
        return jsonify({"message": "Product not found"}), 404

    return jsonify({"products": [dict(item) for item in items]}), 200



# Cart End-points #
@app.route("/cart", methods=["GET" , "POST" , "DELETE"])
def cart():
    if not session.get("user_id") :
        return jsonify({"message": "please log in first"}), 401

    # get all cart items #
    if request.method == "GET":
        conn = open_db_connection()
        cursor = conn.cursor()
        cursor.execute("""SELECT p.id AS product_id,p.name,p.description,p.price,p.stock,p.image_url,c.quantity
                FROM cart c JOIN products p ON c.product_id = p.id WHERE c.user_id = ?""", (session.get("user_id"),))

        rows = cursor.fetchall()
        conn.close()
        return jsonify({"cart": [dict(row) for row in rows]}), 200

    # Add items to cart using product id, quantity #
    elif request.method == "POST":
        product_id=request.json.get("product_id")
        product_quantity=request.json.get("product_quantity")

        # if the quantity is -ve #
        if product_quantity < 0:
            return jsonify({"message": "product quantity is negative"}), 400

        conn = open_db_connection()
        cursor = conn.cursor()
        existing_product=cursor.execute("select * from cart where user_id=? and product_id=?",(session.get("user_id"),product_id)).fetchone()

        # check product existence and stock
        shop_product = cursor.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()
        if not shop_product:
            conn.close()
            return jsonify({"message": "Product not found"}), 404

        if shop_product["stock"] < product_quantity:
            conn.close()
            return jsonify({"message": "Not enough stock"}), 400

        # if the product is in the cart #
        if existing_product:
            cursor.execute("UPDATE cart SET quantity = ? WHERE user_id = ? AND product_id = ?",
                           (existing_product["quantity"] + product_quantity, session.get("user_id"), product_id))
            # subtract the number bought from the shop #
            shop_product_count = cursor.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()
            cursor.execute("UPDATE products SET stock = ? WHERE id = ?",(shop_product_count["stock"] - product_quantity, product_id))
            conn.commit()
            conn.close()
            return jsonify({"message": "product updated successfully"}), 200

        cursor.execute("insert into cart (user_id, product_id, quantity) values (?,?,?)",(session.get("user_id"),product_id,product_quantity))
        # subtract the number bought from the shop #
        shop_product_count = cursor.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()
        cursor.execute("UPDATE products SET stock = ? WHERE id = ?",(shop_product_count["stock"] - product_quantity, product_id))
        conn.commit()
        conn.close()
        return jsonify({"message": "Product added successfully"}), 200

    # Delete item from the cart #
    elif request.method == "DELETE":
        product_id=request.json.get("product_id")
        conn = open_db_connection()
        cursor = conn.cursor()
        shop_product_count = cursor.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()
        cart_product_count=cursor.execute("SELECT quantity FROM cart WHERE product_id = ? and user_id=?", (product_id,session.get("user_id"))).fetchone()
        cursor.execute("UPDATE products SET stock = ? WHERE id = ?",(shop_product_count["stock"] + cart_product_count["quantity"], product_id))
        cursor.execute("delete from cart where product_id=? and user_id=?", (product_id,session.get("user_id")))

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({"message": f"No product with ID {product_id} found"}), 404

        conn.commit()
        conn.close()
        return jsonify({"message":f"the product no. {product_id} was deleted successfully"}), 200

    return jsonify({"message": "invalid method"}), 405

# clear all item from the cart #
@app.route("/cart/clear", methods=["DELETE"])
def clear_cart():
    if not session.get("user_id"):
        return jsonify({"message": "please log in first"}), 401

    conn = open_db_connection()
    cursor = conn.cursor()

    # get all cart items for the user
    cart_items = cursor.execute("SELECT product_id, quantity FROM cart WHERE user_id = ?", (session.get("user_id"),)).fetchall()

    # if cart is empty
    if not cart_items:
        conn.close()
        return jsonify({"message": "cart is already empty"}), 200

    # restore stock for each product
    for item in cart_items:
        product_id = item["product_id"]
        quantity = item["quantity"]

        shop_product = cursor.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()
        if shop_product:
            new_stock = shop_product["stock"] + quantity
            cursor.execute("UPDATE products SET stock = ? WHERE id = ?", (new_stock, product_id))

    # delete all cart items for the user
    cursor.execute("DELETE FROM cart WHERE user_id = ?", (session.get("user_id"),))

    conn.commit()
    conn.close()
    return jsonify({"message": f"cart cleared, {len(cart_items)} items returned to stock"}), 200

