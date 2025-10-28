# simple_routes.py
print("Creating simple routes file...")

# Simple routes content
routes_content = """from flask import Blueprint, request, jsonify, current_app
from app import db
from app.models import User, LostItem, FoundItem, Match
import os
import json
from werkzeug.utils import secure_filename
from datetime import datetime

# Simple Image Matcher
class ImageMatcher:
    def __init__(self):
        pass
    
    def extract_features(self, image_path):
        return {"simple": True}
    
    def compare_images(self, features1, features2):
        return 50.0
    
    def find_similar_items(self, query_features, found_items, threshold=25.0):
        return []

matcher = ImageMatcher()
main = Blueprint('main', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@main.route('/')
def home():
    return jsonify({'message': 'API is running!'})

# USER ENDPOINT
@main.route('/api/users', methods=['POST'])
def create_user():
    try:
        data = request.json
        user = User(
            email=data['email'],
            name=data['name'],
            phone=data.get('phone', '')
        )
        db.session.add(user)
        db.session.commit()
        return jsonify({
            "message": "User created successfully", 
            "user_id": user.id
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# LOST ITEMS
@main.route('/api/lost-items', methods=['POST'])
def create_lost():
    return jsonify({"message": "Lost item endpoint works"}), 201

@main.route('/api/lost-items', methods=['GET'])
def get_lost():
    return jsonify({"lost_items": []})

# FOUND ITEMS
@main.route('/api/found-items', methods=['POST'])
def create_found():
    return jsonify({"message": "Found item endpoint works"}), 201

@main.route('/api/found-items', methods=['GET'])
def get_found():
    return jsonify({"found_items": []})

# SEARCH
@main.route('/api/search/matches', methods=['POST'])
def search():
    return jsonify({"matches": []})
"""

# Write to routes.py
with open('app/routes.py', 'w') as f:
    f.write(routes_content)

print("✅ Simple routes file created!")
print("Testing imports...")

# Test if it works
try:
    from app import create_app
    app = create_app()
    print("✅ App created successfully!")
    
    # Show endpoints
    print("📋 Available endpoints:")
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':
            methods = ', '.join(rule.methods)
            print(f"  {methods:15} {rule.rule}")
            
except Exception as e:
    print(f"❌ Error: {e}")