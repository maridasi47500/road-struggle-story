from flask import Blueprint, render_template

bp = Blueprint("main", __name__)

CHARACTERS = [
    {"name": "Lina", "role": "Lead singer", "conflict": "Stage anxiety"},
    {"name": "Milo", "role": "Songwriter/keyboardist", "conflict": "Feels overshadowed"},
    {"name": "Tara", "role": "Dancer/manager", "conflict": "Secret burnout"},
    {"name": "Jonas", "role": "Sound tech / rapper", "conflict": "Self‑sabotage"},
]

@bp.route("/")
def index():
    return render_template("index.html")

@bp.route("/characters")
def characters():
    return render_template("characters.html", characters=CHARACTERS)

@bp.route("/episodes")
def episodes():
    # placeholder episodes
    eps = [
        {"title": "The Van Breaks Down", "logline": "First gig, first disaster."},
        {"title": "Twelve People in the Crowd", "logline": "Small audience, big turning point."},
    ]
    return render_template("episodes.html", episodes=eps)
