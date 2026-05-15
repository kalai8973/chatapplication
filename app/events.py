from flask import request
from flask_login import current_user
from flask_socketio import emit, join_room, leave_room
from app import socketio, db
from app.models import Message, Room, User
from datetime import datetime

@socketio.on('connect')
def handle_connect():
    if current_user.is_authenticated:
        current_user.is_online = True
        current_user.last_seen = datetime.utcnow()
        db.session.commit()
        
        join_room(f'user_{current_user.id}')
        print(f'User {current_user.username} connected')

@socketio.on('disconnect')
def handle_disconnect():
    if current_user.is_authenticated:
        current_user.is_online = False
        db.session.commit()
        print(f'User {current_user.username} disconnected')

@socketio.on('join_room')
def handle_join_room(data):
    room_id = data['room_id']
    room = Room.query.get(room_id)
    
    if room:
        join_room(f'room_{room_id}')
        emit('user_joined', {
            'user_id': current_user.id,
            'username': current_user.username,
            'room_id': room_id
        }, room=f'room_{room_id}')

@socketio.on('send_message')
def handle_send_message(data):
    room_id = data['room_id']
    content = data['content'].strip()
    
    if content:
        message = Message(
            content=content,
            user_id=current_user.id,
            room_id=room_id
        )
        db.session.add(message)
        db.session.commit()
        
        message_data = {
            'id': message.id,
            'content': message.content,
            'username': current_user.username,
            'user_id': current_user.id,
            'timestamp': message.timestamp.isoformat(),
            'room_id': room_id
        }
        
        emit('new_message', message_data, room=f'room_{room_id}')