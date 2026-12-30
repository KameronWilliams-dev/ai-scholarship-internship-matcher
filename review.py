import json
from collections import Counter

from app import create_app
from app.match import match_score
from app.models import Posting

app = create_app()
with app.app_context():
    all_missing = Counter()

    for p in Posting.query.all():
        technologies = json.loads(p.technologies)
        score , missing = match_score(technologies)
        all_missing.update(missing)

        print(f"\n{p.organization} | {p.title}")
        print(f"    Match: {score}%" if score is not None else "    Match: no technolgies listed")
        print(f"    Missing: {', '.join(missing)}")
    print("\nMost common skills you're missing:")
    for skill, count in all_missing.most_common(5):
        print(f"    {skill}: {count} postings")