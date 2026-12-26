
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv
import os
import logging

# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise RuntimeError("MONGO_URI is missing from .env file")

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

# Select database and collection
db = client["student_database"]
students_collection = db["items"]


# Home page - Display form
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# Todo page - Display form
@app.route("/todo", methods=["GET"])
def home():
    return render_template("to_do.html")


# Handle todo submission
@app.route("/submittodoitem", methods=["POST"])
def submit():

    itemname = request.form.get("itemname", "").strip()
    description = request.form.get("description", "").strip()

    # Basic validation
    if not name or not course:
        return render_template(
            "to_do.html",
            error="All fields are required.",
            itemname=itemname,
            description=description
        ), 400
    # Prepare item data
    item_data = {
        "itemName": itemname,
        "itemDescription": description
    }
    try:
        # Insert data into MongoDB
        students_collection.insert_one(item_data)

        # Redirect after successful insertion
        return redirect(url_for("success"))

    except PyMongoError:
        logger.exception("MongoDB insertion failed")

        # Display error on same page
        return render_template(
            "to_do.html",
            error="Unable to save data. Please try again.",
            itemname=itemname,
            description=description
        ), 500



# Handle form submission
@app.route("/submit", methods=["POST"])
def submit():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()

    # Basic validation
    if not name or not email or not course:
        return render_template(
            "index.html",
            error="All fields are required.",
            name=name,
            email=email,
            course=course
        ), 400

    # Prepare student data
    student_data = {
        "name": name,
        "email": email,
        "course": course
    }

    try:
        # Insert data into MongoDB
        students_collection.insert_one(student_data)

        # Redirect after successful insertion
        return redirect(url_for("success"))

    except PyMongoError:
        logger.exception("MongoDB insertion failed")

        # Display error on same page
        return render_template(
            "index.html",
            error="Unable to save data. Please try again.",
            name=name,
            email=email,
            course=course
        ), 500


# Success page
@app.route("/success", methods=["GET"])
def success():
    return render_template("success.html")


# Start Flask server
if __name__ == "__main__":
    app.run(debug=True)
