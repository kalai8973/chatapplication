from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager


# =========================
# USER MODEL
# =========================
class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(64),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(db.String(128))

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    last_seen = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    is_online = db.Column(
        db.Boolean,
        default=False
    )

    avatar = db.Column(
        db.String(200),
        default='default_avatar.png'
    )

    # Password Set
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    # Password Check
    def check_password(self, password):
        return check_password_hash(
            self.password_hash,
            password
        )

    def __repr__(self):
        return f'<User {self.username}>'


# =========================
# ROOM MODEL
# =========================
class Room(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    description = db.Column(db.Text)

    is_public = db.Column(
        db.Boolean,
        default=True
    )

    created_by = db.Column(
        db.Integer,
        db.ForeignKey('user.id')
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    max_users = db.Column(
        db.Integer,
        default=50
    )

    # Relationship with User
    creator = db.relationship(
        'User',
        backref='created_rooms'
    )

    def __repr__(self):
        return f'<Room {self.name}>'


# =========================
# ROOM MEMBERSHIP MODEL
# =========================
class RoomMembership(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )

    room_id = db.Column(
        db.Integer,
        db.ForeignKey('room.id'),
        nullable=False
    )

    joined_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    is_admin = db.Column(
        db.Boolean,
        default=False
    )

    def __repr__(self):
        return f'<Membership User:{self.user_id} Room:{self.room_id}>'


# =========================
# MESSAGE MODEL
# =========================
class Message(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    content = db.Column(
        db.Text,
        nullable=False
    )

    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )

    room_id = db.Column(
        db.Integer,
        db.ForeignKey('room.id'),
        nullable=False
    )

    # Relationship with User
    author = db.relationship(
        'User',
        backref='messages'
    )

    # Relationship with Room
    room = db.relationship(
        'Room',
        backref='messages'
    )

    def __repr__(self):
        return f'<Message {self.content}>'


# =========================
# LOGIN MANAGER
# =========================
@login_manager.user_loader
def load_user(id):
    return User.query.get(int(id))