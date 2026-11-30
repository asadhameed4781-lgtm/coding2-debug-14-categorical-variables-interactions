"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "38b69c7bed73f1e44b2b93e2f1fff2d8"
GRADE_HASH = "dea3f10522b9c0e833e6597b6ab515e878f5e11da31bbf3805d42db182e1308a"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
