from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your-secret-key-change-this"

# Sample blog posts data
posts = [
    {
        "id": 1,
        "title": "Welcome to My Website",
        "author": "Admin",
        "date": "2024-01-15",
        "content": "This is my first blog post. Welcome to my simple Flask website!",
    },
    {
        "id": 2,
        "title": "Learning Flask",
        "author": "Admin",
        "date": "2024-01-20",
        "content": "Flask is a lightweight web framework for Python. It's great for beginners!",
    },
    {
        "id": 3,
        "title": "Building a Website",
        "author": "Admin",
        "date": "2024-01-25",
        "content": "Building a website with Flask is easy and fun. Try it yourself!",
    },
]

@app.route("/")
def home():
    return render_template("index.html", title="Home")

@app.route("/about")
def about():
    return render_template("about.html", title="About")

@app.route("/blog")
def blog():
    return render_template("blog.html", title="Blog", posts=posts)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        # In a real app, you'd save this to a database or send email
        print(f"New message from {name} ({email}): {message}")
        flash(f"Thanks {name}! Your message has been sent.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html", title="Contact")

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html", title="404"), 404

@app.context_processor
def inject_year():
    return {"current_year": datetime.now().year}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)