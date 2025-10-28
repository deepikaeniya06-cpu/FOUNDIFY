# fix_routes_no_db.py
routes_content = '''from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from datetime import timedelta

main = Blueprint('main', __name__)

# NO DATABASE IMPORTS AT ALL

@main.route('/api/auth/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        print("📝 Signup endpoint called - NO DATABASE")
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({"error": "Email and password are required"}), 400
        
        if data.get('password') != data.get('confirm_password'):
            return jsonify({"error": "Passwords do not match"}), 400
        
        # Simple success response
        return jsonify({
            "message": "User created successfully",
            "user": {
                "id": 1,
                "name": data.get('name', 'Test User'),
                "email": data['email']
            },
            "access_token": "mock_token_12345"
        }), 201
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@main.route('/')
def hello():
    return jsonify({"message": "API is running!"})
'''

with open('app/routes.py', 'w') as f:
    f.write(routes_content)

print("✅ Routes updated with NO database references!")