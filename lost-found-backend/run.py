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