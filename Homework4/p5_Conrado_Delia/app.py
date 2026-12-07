from csv import DictReader, DictWriter
from datetime import datetime
from pathlib import Path
import os
import re

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "homework4-p5-development-key")

BASE_DIR = Path(__file__).resolve().parent
COMMENTS_FILE = BASE_DIR / "comments.csv"
FIELDNAMES = ["author", "timestamp", "comment", "hashtags"]


def ensure_comments_file():
    if not COMMENTS_FILE.exists():
        with COMMENTS_FILE.open("w", newline="", encoding="utf-8") as file:
            DictWriter(file, fieldnames=FIELDNAMES).writeheader()


def read_comments():
    ensure_comments_file()
    with COMMENTS_FILE.open("r", newline="", encoding="utf-8") as file:
        comments = list(DictReader(file))
    return list(reversed(comments))


def save_comment(author, comment, hashtags):
    ensure_comments_file()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with COMMENTS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow({
            "author": author,
            "timestamp": timestamp,
            "comment": comment,
            "hashtags": hashtags,
        })


def extract_hashtags(text):
    hashtags = re.findall(r"#[A-Za-z0-9_]+", text)
    unique_hashtags = list(dict.fromkeys(tag.lower() for tag in hashtags))
    return ", ".join(unique_hashtags)


def search_comments(author, search_items):
    author = author.strip().lower()
    terms = search_items.lower().split()
    matches = []

    for comment in read_comments():
        if author and author not in comment["author"].lower():
            continue

        searchable_text = "{} {}".format(
            comment["comment"].lower(),
            comment["hashtags"].lower(),
        )
        if all(term in searchable_text for term in terms):
            matches.append(comment)

    return matches


@app.route("/", methods=["GET", "POST"])
def index():
    error = None

    if request.method == "POST":
        submitted_name = request.form.get("author", "").strip()
        comment = request.form.get("comment", "").strip()
        author = submitted_name or session.get("author", "").strip()

        if not author:
            error = "Please enter your name."
        elif not comment:
            error = "Please enter a comment."
        else:
            session["author"] = author
            save_comment(author, comment, extract_hashtags(comment))
            return redirect(url_for("index"))

    return render_template(
        "index.html",
        author=session.get("author", ""),
        comments=read_comments(),
        error=error,
    )


@app.route("/search", methods=["GET", "POST"])
def search():
    search_author = request.values.get("search_author", "").strip()
    search_items = request.values.get("search_items", "").strip()
    comments = search_comments(search_author, search_items)

    return render_template(
        "search.html",
        author=session.get("author", ""),
        search_author=search_author,
        search_items=search_items,
        comments=comments,
    )


if __name__ == "__main__":
    app.run(debug=True)
