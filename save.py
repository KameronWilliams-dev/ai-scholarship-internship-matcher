import json

from app import create_app
from app.extract import extract_posting
from app.models import Posting, db

def save_post():
    with open ("data/postings/posting1.txt", encoding = "utf-8") as file:
        text = file.read()
        data = extract_posting(text)

        posting = Posting(
            title=data["title"],
            organization=data["organization"],
            required_skills=json.dumps(data["required_skills"]),
            link="https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/Honeywell/job/155557/",
            type = data["type"],
            deadline = data["deadline"],
            location = data["eligibility"],
            preferred_skills=json.dumps(data["preferred_skills"]),
        )
        db.session.add(posting)
        db.session.commit()
    



if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        save_post()
        print(f"Postings in database: {Posting.query.count()}")