from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_socketio import SocketIO  # Add this import

db = SQLAlchemy()
socketio = SocketIO()  # Initialize SocketIO here

def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lostfound.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    CORS(app)
    socketio.init_app(app, cors_allowed_origins="*")  # Initialize SocketIO with app
    
    from app.routes import main
    app.register_blueprint(main)
    
    # Import and register socket events
    from app import routes
    routes.register_socket_events(socketio)
    
    return app
