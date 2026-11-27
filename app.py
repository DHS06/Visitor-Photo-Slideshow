
from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db_connection, init_db

app = Flask(__name__)

app.secret_key = "development-secret-key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()

    # Basic validation
    if not name or not email:
        flash("Please enter your name and email.")
        return redirect(url_for("home"))

    connection = get_db_connection()

    visitor = connection.execute(
        "SELECT * FROM visitors WHERE email = ?",
        (email,)
    ).fetchone()

    if visitor:
        visitor_id = visitor["visitor_id"]
        visitor_name = visitor["name"]

        # Update the name if the visitor has changed it
        connection.execute(
            "UPDATE visitors SET name = ? WHERE visitor_id = ?",
            (name, visitor_id)
        )

        message = f"Welcome back, {name}!"

    else:
        cursor = connection.execute(
            "INSERT INTO visitors (name, email) VALUES (?, ?)",
            (name, email)
        )

        visitor_id = cursor.lastrowid
        message = f"Welcome, {name}! Your registration is successful."

    connection.commit()
    connection.close()

    flash(message)

    return redirect(url_for("upload_page", visitor_id=visitor_id))


@app.route("/upload/<int:visitor_id>")
def upload_page(visitor_id):

    connection = get_db_connection()

    visitor = connection.execute(
        "SELECT * FROM visitors WHERE visitor_id = ?",
        (visitor_id,)
    ).fetchone()

    connection.close()

    if not visitor:
        return "Visitor not found", 404

    return f"""
        <h1>Welcome {visitor['name']}!</h1>
        <p>Your visitor registration is successful.</p>
        <p>Next, you will upload your photos.</p>
    """


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
