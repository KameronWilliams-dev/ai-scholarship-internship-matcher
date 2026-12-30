from app import create_app
from app.models import Posting

app = create_app()
with app.app_context():
    for p in Posting.query.all():
        print(f"{p.id}. {p.organization} | {p.title} | deadline: {p.deadline} | {p.type}")
        print(f"   Eligibility: {p.eligibility}")
        print(f"   Required: {p.required_skills}")
        print(f"   Preferred: {p.preferred_skills}")
        print(f"   Technologies: {p.technologies}") 