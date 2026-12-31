import json
import os
from flask import Flask, render_template

from app.match import match_score
from app.models import Posting,db

def create_app():
    app = Flask(__name__)
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(base_dir, "data", "matcher.db")
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        rows = []
        for p in Posting.query.all():
            score, missing = match_score(json.loads(p.technologies or "[]"))
            rows.append({"posting": p, "score": score, "missing": missing})
        rows.sort(key=lambda r: r["score"] if r["score"] is not None else -1, reverse=True)
        return render_template("index.html", rows=rows)

    return app