import os
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_notice():

    if "notice" not in request.files:
        return "No file selected!"

    file = request.files["notice"]

    if file.filename == "":
        return "Please select a file!"

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)

        file.save(
            os.path.join(app.config["UPLOAD_FOLDER"], filename)
        )

        return render_template(
            "result.html",
            filename=filename
        )

    return "Invalid file! Please upload PDF, JPG or PNG."


if __name__ == "__main__":
    app.run(debug=True)