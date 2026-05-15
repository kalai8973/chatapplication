from app import create_app, db
from app.models import User, Room, Message, RoomMembership

app = create_app()

with app.app_context():

    # Create all tables
    db.drop_all()
    db.create_all()

    print("✅ Database tables created!")

    # Default rooms
    default_rooms = [
        {
            "name": "General",
            "description": "General discussion room"
        },
        {
            "name": "Python",
            "description": "Python developers room"
        },
        {
            "name": "Technology",
            "description": "Technology discussion room"
        }
    ]

    for room_data in default_rooms:

        room = Room(
            name=room_data["name"],
            description=room_data["description"]
        )

        db.session.add(room)

    # Test user
    test_user = User(
        username='test',
        email='test@example.com'
    )

    test_user.set_password('password')

    db.session.add(test_user)

    db.session.commit()

    print("✅ Default rooms added!")
    print("✅ Test user created!")
    print("✅ Database initialization completed!")