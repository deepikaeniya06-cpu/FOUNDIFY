from app import create_app, db, socketio  # Add socketio import
import sys

def main():
    try:
        print("🔧 Starting application...")
        app = create_app()
        
        print("🔧 Setting up database...")
        with app.app_context():
            db.create_all()
            print("✅ Database tables created!")
            # Seed minimal demo data for visibility if empty
            try:
                from app.models import User, LostItem, FoundItem
                if User.query.count() == 0:
                    from werkzeug.security import generate_password_hash
                    demo = User(email='demo@foundify.local', name='Demo User', phone='0000000000', password_hash=generate_password_hash('Demo1234!'))
                    db.session.add(demo)
                    db.session.commit()
                    print("🌱 Seeded demo user: demo@foundify.local / Demo1234!")
                demo_user = User.query.filter_by(email='demo@foundify.local').first()
                if demo_user:
                    if LostItem.query.count() == 0 and FoundItem.query.count() == 0:
                        import datetime as _dt
                        li1 = LostItem(
                            user_id=demo_user.id,
                            title='Black Wallet',
                            description='Lost near Central Park. Contains ID and credit cards.',
                            category='bags',
                            location_lost='Central Park',
                            date_lost=_dt.datetime.now(_dt.timezone.utc),
                            image_path='',
                        )
                        li2 = LostItem(
                            user_id=demo_user.id,
                            title='iPhone 12',
                            description='Black case with a cracked screen.',
                            category='electronics',
                            location_lost='5th Ave Taxi',
                            date_lost=_dt.datetime.now(_dt.timezone.utc),
                            image_path='',
                        )
                        fi1 = FoundItem(
                            user_id=demo_user.id,
                            title='Blue Backpack',
                            description='Found at the library. Contains books.',
                            category='bags',
                            location_found='City Library',
                            date_found=_dt.datetime.now(_dt.timezone.utc),
                            image_path='',
                        )
                        fi2 = FoundItem(
                            user_id=demo_user.id,
                            title='Umbrella',
                            description='Red umbrella found on the bus.',
                            category='other',
                            location_found='Bus 42',
                            date_found=_dt.datetime.now(_dt.timezone.utc),
                            image_path='',
                        )
                        db.session.add_all([li1, li2, fi1, fi2])
                        db.session.commit()
                        print("🌱 Seeded sample lost/found items for visibility")
            except Exception as se:
                print(f"⚠️ Seeding failed: {se}")
        
        print("🚀 Starting server with WebSocket support on http://localhost:5000")
        print("📡 Real-time photo matching enabled via WebSockets")
        print("📡 Also accessible on your network IP")
        print("⚠️  Press Ctrl+C to stop the server")
        
        # Run the app WITH SocketIO (replace app.run with socketio.run)
        socketio.run(
            app, 
            debug=False, 
            host='0.0.0.0', 
            port=5000, 
            use_reloader=False,
            allow_unsafe_werkzeug=True
        )
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        print("Press Enter to exit...")
        input()
        sys.exit(1)

if __name__ == '__main__':
    main()
