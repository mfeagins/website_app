from flask import Flask, render_template, abort, redirect, url_for, request, flash
from werkzeug.utils import secure_filename
import os
import sqlite3

import DAL

app = Flask(__name__)
app.secret_key = "dev-secret"  # replace in production

# Ensure DB exists
DAL.init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/projects", methods=["GET"])
def projects():
    try:
        rows = DAL.list_projects()
        return render_template("projects.html", projects=rows)
    except sqlite3.OperationalError as e:
        print(f"Database error: {str(e)}")  # This will show in your terminal
        flash(f"Database error: Please ensure the database is properly initialized")
        return render_template("projects.html", projects=[])

@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        image_file_name = request.form.get("image_file_name", "").strip()

        if not title or not description or not image_file_name:
            flash("All fields are required (Title, Description, Image file name).")
            return render_template("project_form.html", project=None)

        DAL.add_project(title, description, image_file_name)
        flash("Project created.")
        return redirect(url_for("projects"))
    return render_template("project_form.html", project=None)

@app.route("/projects/delete/<int:project_id>", methods=["POST"])
def project_delete(project_id):
    try:
        success = DAL.delete_project(project_id)
        if success:
            flash("Project deleted successfully.")
        else:
            flash("Project not found or could not be deleted.")
    except Exception as e:
        print(f"Delete error: {str(e)}")
        flash("Error deleting project.")
    return redirect(url_for("projects"))

@app.route("/<page>")
def page(page):
    try:
        return render_template(f"{page}.html")
    except Exception:
        abort(404)

# also handle '/<page>.html' paths (e.g., /about.html)
@app.route("/<page>.html")
def page_html(page):
    return redirect(url_for('page', page=page))

if __name__ == "__main__":
    # Get port from environment variable or default to 5000
    port = int(os.environ.get("PORT", 5000))
    # Get host from environment variable or default to 0.0.0.0 for Docker
    host = os.environ.get("HOST", "0.0.0.0")
    # Get debug mode from environment variable
    debug = os.environ.get("FLASK_ENV") != "production"
    
    app.run(host=host, port=port, debug=debug)
