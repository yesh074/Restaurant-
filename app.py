"""SPICY. restaurant website.

This is the main file. Run it with:  python app.py
"""

import sqlite3

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_connection, init_db

# Create the Flask application
app = Flask(__name__)

# The secret key protects the login session.
# Change this before putting the website online.
app.secret_key = "change-this-secret-key"

# Only email addresses ending with this can sign up or log in
ALLOWED_DOMAIN = "@care.ac.in"
DOMAIN_ERROR = "Only care.ac.in email addresses are allowed."


def is_allowed_email(email):
    """Return True if the email belongs to care.ac.in."""
    return email.endswith(ALLOWED_DOMAIN)


# ---------- Home / menu page ----------
@app.route("/")
def home():
    # Visitors who are not logged in go to the login page
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Read every dish from the database
    with get_connection() as connection:
        products = connection.execute("SELECT * FROM products").fetchall()

    return render_template("menu/home.html", products=products)


# ---------- Sign up page ----------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    # POST means the visitor submitted the form
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        if not is_allowed_email(email):
            flash(DOMAIN_ERROR)
        elif len(password) < 6:
            flash("Password must contain at least 6 characters.")
        else:
            try:
                # Save the new user. Only the password hash is stored.
                with get_connection() as connection:
                    cursor = connection.execute(
                        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                        (name, email, generate_password_hash(password)),
                    )
                    user_id = cursor.lastrowid

                # Log the new user in
                session["user_id"] = user_id
                session["user_name"] = name
                return redirect(url_for("home"))

            except sqlite3.IntegrityError:
                # Each email address can only be registered once
                flash("Email already registered. Please log in.")

    return render_template("auth/signup.html")


# ---------- Login page ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()

        # Stop here if the email is from another domain
        if not is_allowed_email(email):
            flash(DOMAIN_ERROR)
            return render_template("auth/login.html")

        # Look for a user with this email address
        with get_connection() as connection:
            user = connection.execute(
                "SELECT * FROM users WHERE email = ?",
                (email,),
            ).fetchone()

        # Check that the user exists and the password is correct
        if user and check_password_hash(user["password"], request.form["password"]):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect(url_for("home"))

        flash("Incorrect email or password.")

    return render_template("auth/login.html")


# ---------- Logout page ----------
@app.route("/logout")
def logout():
    # Forget the logged-in user
    session.clear()
    return render_template("auth/logout.html")


# Start the website only when this file is run directly
if __name__ == "__main__":
    init_db()
    app.run(debug=True,port=8000)
