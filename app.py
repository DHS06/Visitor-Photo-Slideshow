from flask import send_from_directory, abort
from dotenv import load_dotenv
import os
import uuid

from io import BytesIO
from flask import jsonify
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

load_dotenv()
from werkzeug.utils import secure_filename
from PIL import Image, UnidentifiedImageError

from database import get_db_connection, init_db


# --------------------------------------------------
# 1. Flask Application Setup
# --------------------------------------------------

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY is missing from the .env file.")


UPLOAD_FOLDER = os.path.join(app.root_path, "private_uploads")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB per photo

MAX_PHOTOS_PER_UPLOAD = 10

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Maximum total request size
app.config["MAX_CONTENT_LENGTH"] = 52 * 1024 * 1024


# --------------------------------------------------
# 2. Image Validation
# --------------------------------------------------


def is_valid_image(file_data, original_filename):

    extension = original_filename.rsplit(".", 1)[-1].lower()

    allowed_formats = {
        "JPEG": {"jpg", "jpeg"},
        "PNG": {"png"},
        "WEBP": {"webp"}
    }

    try:

        # Open image and check its actual format
        image = Image.open(BytesIO(file_data))

        if extension not in allowed_formats.get(image.format, set()):
            return False

        # Protect against excessively large images
        max_pixels = 25_000_000

        if image.width * image.height > max_pixels:
            return False

        # Verify image file integrity
        image.verify()

        return True

    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError
    ):
        return False


# --------------------------------------------------
# 3. Save Uploaded Photo
# --------------------------------------------------

def save_photo(file):

    original_filename = secure_filename(file.filename)

    if not original_filename or "." not in original_filename:
        raise ValueError("Invalid filename.")

    file_data = file.read(MAX_FILE_SIZE + 1)

    if not file_data:
        raise ValueError("An empty file was selected.")

    if len(file_data) > MAX_FILE_SIZE:
        raise ValueError(
            f"{original_filename} exceeds the 5 MB limit."
        )

    if not is_valid_image(file_data, original_filename):
        raise ValueError(
            f"{original_filename} is not a valid supported image."
        )

    extension = original_filename.rsplit(".", 1)[-1].lower()

    # Generate a unique filename
    filename = f"{uuid.uuid4().hex}.{extension}"

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    with open(file_path, "wb") as photo:
        photo.write(file_data)

    return filename, original_filename, len(file_data)


# --------------------------------------------------
# 4. Home Page
# --------------------------------------------------

@app.route("/")
def home():

    return render_template("index.html")


# --------------------------------------------------
# 5. Visitor Registration
# --------------------------------------------------

@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name", "").strip()

    email = request.form.get("email", "").strip().lower()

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


# --------------------------------------------------
# 6. Photo Upload Page (GET)
# --------------------------------------------------

@app.route("/upload/<int:visitor_id>", methods=["GET"])
def upload_page(visitor_id):

    connection = get_db_connection()

    visitor = connection.execute(
        "SELECT * FROM visitors WHERE visitor_id = ?",
        (visitor_id,)
    ).fetchone()

    connection.close()

    if not visitor:
        return "Visitor not found", 404

    return render_template(
        "upload.html",
        visitor=visitor
    )


# --------------------------------------------------
# 7. Upload Photos (POST)
# --------------------------------------------------

@app.route("/upload/<int:visitor_id>", methods=["POST"])
def upload_photos(visitor_id):

    connection = get_db_connection()

    visitor = connection.execute(
        "SELECT * FROM visitors WHERE visitor_id = ?",
        (visitor_id,)
    ).fetchone()

    if not visitor:
        connection.close()
        return "Visitor not found", 404

    # Check visitor consent
    if request.form.get("consent") != "yes":

        connection.close()

        flash("Please give consent before uploading.")

        return redirect(url_for("upload_page", visitor_id=visitor_id))

    files = request.files.getlist("photos")

    selected_files = [
        file for file in files if file.filename
    ]

    if not selected_files:

        connection.close()

        flash("Please select at least one photo.")

        return redirect(url_for("upload_page", visitor_id=visitor_id))

    if len(selected_files) > MAX_PHOTOS_PER_UPLOAD:

        connection.close()

        flash("You can upload a maximum of 10 photos at once.")

        return redirect(url_for("upload_page", visitor_id=visitor_id))

    saved_files = []

    try:

        for file in selected_files:

            filename, original_filename, file_size = save_photo(file)

            saved_files.append(filename)

            connection.execute(
                """
                INSERT INTO photos
                (visitor_id, filename, original_filename,
                 file_size, consent_given)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    visitor_id,
                    filename,
                    original_filename,
                    file_size,
                    1
                )
            )

        connection.commit()

        flash(
            f"Successfully uploaded {len(saved_files)} photo(s)!"
        )

    except ValueError as error:

        connection.rollback()

        for filename in saved_files:

            path = os.path.join(UPLOAD_FOLDER, filename)

            if os.path.exists(path):
                os.remove(path)

        flash(str(error))

    except Exception:

        connection.rollback()

        for filename in saved_files:

            path = os.path.join(UPLOAD_FOLDER, filename)

            if os.path.exists(path):
                os.remove(path)

        app.logger.exception("Photo upload failed")

        flash("Something went wrong while uploading. Please try again.")

    finally:

        connection.close()

    return redirect(url_for("upload_page", visitor_id=visitor_id))


# --------------------------------------------------
# 8. TV / Computer Slideshow Page
# --------------------------------------------------

@app.route("/slideshow")
def slideshow():

    return render_template("slideshow.html")


# --------------------------------------------------
# 9. Get All Approved Photos
# --------------------------------------------------

@app.route("/api/photos")
def get_all_photos():

    connection = get_db_connection()

    photos = connection.execute(
        """
        SELECT photos.photo_id,
               photos.filename,
               visitors.name
        FROM photos
        JOIN visitors
        ON photos.visitor_id = visitors.visitor_id
        WHERE photos.is_active = 1
        AND photos.consent_given = 1
        ORDER BY photos.uploaded_at ASC,
                 photos.photo_id ASC
        """
    ).fetchall()

    connection.close()

    photo_list = []

    for photo in photos:

        photo_list.append({
            "photo_id": photo["photo_id"],
            "filename": photo["filename"],
            "visitor_name": photo["name"],
           "url": url_for(
                "serve_photo",
                photo_id=photo["photo_id"]
            )
        })

    response = jsonify(photo_list)
    response.headers["Cache-Control"] = "no-store"

    return response


# --------------------------------------------------
# 10. Run Application
# --------------------------------------------------

@app.route("/photo/<int:photo_id>")
def serve_photo(photo_id):

    connection = get_db_connection()

    photo = connection.execute(
        """
        SELECT filename
        FROM photos
        WHERE photo_id = ?
        AND is_active = 1
        AND consent_given = 1
        """,
        (photo_id,)
    ).fetchone()

    connection.close()

    if not photo:
        abort(404)

    return send_from_directory(
        UPLOAD_FOLDER,
        photo["filename"]
    )

@app.errorhandler(413)
def request_entity_too_large(error):

    return (
        "Upload too large. Please upload a maximum of "
        "10 photos, each up to 5 MB.",
        413
    )
# --------------------------------------------------



# 8. Run Application
# --------------------------------------------------

if __name__ == "__main__":

    init_db()

    app.run(debug=True)
