import json
import os

from app import create_app
from app.extract import extract_posting
from app.models import Posting, db

def save_post(path):
    with open (path, encoding = "utf-8") as file:
        text = file.read()
        link = text.splitlines()[1].strip()

        if Posting.query.filter_by(link = link).first() is not None:
            print(f"Skipping {path} (already saved)")
            return

        
        data = extract_posting(text)

        posting = Posting(
            title=data["title"],
            organization=data["organization"],
            required_skills=json.dumps(data["required_skills"]),
            link = link,          
            type = data["type"],
            deadline = data["deadline"],
            eligibility = data["eligibility"],
            location = data["location"],
            preferred_skills=json.dumps(data["preferred_skills"]),
            technologies = json.dumps(data["technologies"])
        )
        db.session.add(posting)
        db.session.commit()
    



if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        for name in os.listdir("data/postings"):
            save_post(f"data/postings/{name}")
        print(f"Postings in database: {Posting.query.count()}")