# AI Internship & Scholarship Matcher

A Python tool that reads internship and scholarship postings, uses the Claude API to pull out the key details, and scores how well each one matches my skills.

## Live Demo: https://internship-matcher-e6w5.onrender.com

## What it does
- **Extracts** title, organization, deadline, location, eligibility, skills, and technologies from a pasted posting
- **Saves** each posting to a SQLite database, skipping ones already saved so they don't cost another API call
- **Scores** each posting by the percentage of its technologies I already know
- **Reports** the skills I'm missing most often across all my applications

## Accuracy
I tested extraction on 10 real postings I applied to:

| Field | Correct |
|---|---|
| Deadline | 10 / 10 (7 had no deadline, and it correctly returned none instead of guessing) |
| Eligibility | 10 / 10 |
| Organization | 10 / 10 |
| Skills | 7 / 10 before adding a separate technologies field |

## What I learned
- AI responses don't always come back in the shape you expect. I added handling for thinking blocks, code fences, and cut-off responses.
- Checking the database before calling the API makes repeat runs free and instant.
- Long skill phrases are hard to compare, so I added a short "technologies" list just for matching.

## Tech stack
Python, Claude API, Flask, SQLAlchemy, SQLite, pytest

## Running it
1. Create a virtual environment and run `pip install -r requirements.txt`
2. Add your API key to a `.env` file: `ANTHROPIC_API_KEY=your-key`
3. Put postings in `data/postings/` as `.txt` files (link on line 2)
4. Run `python save.py`, then `python review.py`

## Next steps
- Score required and preferred skills separately
- A web page to view and filter the tracker
- Flag postings whose deadlines have passed
