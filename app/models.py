from app import db


class Resume(db.Model):
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100)
    )

    email = db.Column(
        db.String(120)
    )

    phone = db.Column(
        db.String(20)
    )

    skills = db.Column(
        db.Text
    )

    education = db.Column(
        db.Text
    )

    filename = db.Column(
        db.String(200)
    )