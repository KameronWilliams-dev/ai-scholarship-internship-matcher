from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Posting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(500))
    organization = db.Column(db.String(500), nullable = False)
    type = db.Column(db.String(20))
    deadline = db.Column(db.String(500))
    location = db.Column(db.String(500))
    link = db.Column(db.String(500))
    status = db.Column(db.String(20), default = "saved" )
    eligibility = db.Column(db.Text())
    required_skills = db.Column(db.Text())
    preferred_skills = db.Column(db.Text())
    technologies = db.Column(db.Text())

