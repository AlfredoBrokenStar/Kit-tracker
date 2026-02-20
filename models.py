from datetime import datetime, timezone

from database import db


class Kit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    brand = db.Column(db.String(100), default="")
    line = db.Column(db.String(100), default="")
    grade = db.Column(db.String(50), default="")
    scale = db.Column(db.String(50), default="")
    status = db.Column(db.String(20), nullable=False, default="Backlog")
    notes = db.Column(db.Text, default="")
    date_added = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    date_completed = db.Column(db.DateTime, nullable=True)

    def __repr__(self):
        return f"<Kit {self.name}>"
