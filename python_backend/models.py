from python_backend import database
import datetime



db = database.db

class User(db.Model):  # type: ignore -- linting doesn't like this class
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    password_hash = db.Column(db.String(64), nullable=False)
    is_admin = db.Column(db.Boolean, nullable=False, default=False)
    is_frozen = db.Column(db.Boolean, nullable=False, default=False)
    last_login = db.Column(db.DateTime, nullable=True)
    phone = db.Column(db.String(14))

    # the "many" side of a one-to-many relationship
    records = db.relationship("Record", backref="user", lazy=True)


class Record(db.Model):  # type: ignore
    id = db.Column(db.Integer, primary_key=True)
    date_checked_out = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.datetime.now(datetime.timezone.utc)
    )
    date_due = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.datetime.now(datetime.timezone.utc)+\
            datetime.timedelta(days=7)
    )
    date_checked_in = db.Column(db.DateTime, nullable=True)
    
    # the "one" side of a one-to-many relationship
    item_id = db.Column(db.Integer, db.ForeignKey("item.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

