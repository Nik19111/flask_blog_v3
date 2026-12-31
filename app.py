from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
db = SQLAlchemy(app)


class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.Text, nullable=False)
    text = db.Column(db.Text, nullable=False)


@app.cli.command("init-db")
def init_db():
    """Initialization"""
    db.create_all()
    print("База данных создана")


@app.route("/")
def index():
    notes = Notes.query.all()
    return render_template("index.html", notes=notes)


@app.route("/add_note", methods=["GET", "POST"])
def add_note():
    if request.method == "POST":
        title = request.form["title"]
        text = request.form["text"]
        note = Notes(title=title, text=text)
        db.session.add(note)
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("add_note.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
