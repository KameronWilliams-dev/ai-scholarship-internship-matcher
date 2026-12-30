from app.match import match_score


def test_full_match():
    assert match_score(["Python", "Git"]) == (100, [])


def test_partial_match():
    assert match_score(["Python", "AWS", "Git", "Docker"]) == (50, ["AWS", "Docker"])


def test_ignores_capitals():
    assert match_score(["python", "GIT"]) == (100, [])


def test_empty_list():
    assert match_score([]) == (None, [])