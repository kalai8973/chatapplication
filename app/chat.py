from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user
from app import db
from app.models import Room, Message, User, RoomMembership

bp = Blueprint('chat', __name__)

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    # Get all public rooms
    public_rooms = Room.query.filter_by(is_public=True).all()
    
    # Get online users
    online_users = User.query.filter_by(is_online=True).all()
    
    return render_template('chat/index.html', 
                         public_rooms=public_rooms,
                         online_users=online_users)

@bp.route('/room/<int:room_id>')
@login_required
def room(room_id):
    room = Room.query.get_or_404(room_id)
    
    # Get room messages
    messages = Message.query.filter_by(room_id=room_id).order_by(
        Message.timestamp.asc()
    ).limit(100).all()
    
    return render_template('chat/room.html', 
                         room=room, 
                         messages=messages)