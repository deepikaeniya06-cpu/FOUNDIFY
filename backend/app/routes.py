from flask import Blueprint, request, jsonify
from app import db, socketio  # Add socketio import
from app.models import User, LostItem, FoundItem
from flask import current_app, send_from_directory
import os
import base64
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_socketio import emit  # Add this import
import time
import random
import json  # Add this import

print("=== LOADING ROUTES ===")

main = Blueprint('main', __name__)

# BASIC ROUTES (keep your existing ones)
@main.route('/')
def home():
    return jsonify({'message': 'Lost and Found API is working!'})

@main.route('/api/test')
def test():
    return jsonify({'message': 'Test endpoint works!'})

# EXISTING USER ROUTES (keep these)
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
            'message': 'User created successfully', 
            'user_id': user.id
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# AUTH ROUTES (keep these)
@main.route('/api/auth/signup', methods=['POST'])
def signup():
    try:
        data = request.json
        print(f"Signup request: {data}")
        
        # Validation
        if not data.get('email') or not data.get('password'):
            return jsonify({"error": "Email and password are required"}), 400
        
        if data.get('password') != data.get('confirm_password'):
            return jsonify({"error": "Passwords do not match"}), 400
        
        # Check if user already exists
        if User.query.filter_by(email=data['email']).first():
            return jsonify({"error": "User already exists with this email"}), 400
        
        # Create new user with password
        user = User(
            email=data['email'],
            name=data.get('name', ''),
            phone=data.get('phone', '')
        )
        # Set the password
        user.password_hash = generate_password_hash(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({
            "message": "User created successfully!",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
        }), 201
        
    except Exception as e:
        print(f"Signup error: {e}")
        return jsonify({"error": str(e)}), 400

@main.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.json
        print(f"Login request: {data}")
        
        # Validation
        if not data.get('email') or not data.get('password'):
            return jsonify({"error": "Email and password are required"}), 400
        
        # Find user
        user = User.query.filter_by(email=data['email']).first()
        if not user:
            return jsonify({"error": "Invalid email or password"}), 401
        
        # Check password
        if not check_password_hash(user.password_hash, data['password']):
            return jsonify({"error": "Invalid email or password"}), 401
        
        return jsonify({
            "message": "Login successful!",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
        }), 200
        
    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({"error": str(e)}), 400

# ========== ADD THESE PHOTO MATCHING ROUTES ==========

@main.route('/api/photo-match/upload', methods=['POST'])
def upload_photos_for_matching():
    """Upload lost and found photos for matching"""
    try:
        data = request.json
        print(f"Photo upload request: {data.keys() if data else 'No data'}")
        
        # In real app, you'd handle file uploads
        lost_photo_url = data.get('lost_photo_url')
        found_photo_url = data.get('found_photo_url')
        
        if not lost_photo_url or not found_photo_url:
            return jsonify({"error": "Both lost and found photo URLs are required"}), 400
        
        # Generate a match session ID for tracking progress
        session_id = f"match_{int(time.time())}_{random.randint(1000, 9999)}"
        
        return jsonify({
            "message": "Photos uploaded successfully",
            "session_id": session_id,
            "status": "processing_started"
        }), 200
        
    except Exception as e:
        print(f"Photo upload error: {e}")
        return jsonify({"error": str(e)}), 400

@main.route('/api/photo-match/progress/<session_id>', methods=['GET'])
def get_matching_progress(session_id):
    """Get real-time progress of photo matching"""
    try:
        print(f"Progress request for session: {session_id}")
        
        # Simulate different stages of processing
        progress_stages = [
            {"step": 1, "name": "uploading", "progress": 10, "message": "Photos uploaded successfully"},
            {"step": 2, "name": "analyzing", "progress": 30, "message": "Detecting faces in both photos"},
            {"step": 3, "name": "extracting", "progress": 50, "message": "Extracting facial features and landmarks"},
            {"step": 4, "name": "comparing", "progress": 75, "message": "Comparing features for matches"},
            {"step": 5, "name": "calculating", "progress": 90, "message": "Calculating similarity score"},
            {"step": 6, "name": "complete", "progress": 100, "message": "Matching complete"}
        ]
        
        # Simulate progress based on session_id or time
        session_time = int(session_id.split('_')[1]) if '_' in session_id else time.time()
        elapsed = time.time() - session_time
        
        # Determine current stage based on elapsed time
        if elapsed < 2:
            current_stage = progress_stages[0]
        elif elapsed < 4:
            current_stage = progress_stages[1]
        elif elapsed < 6:
            current_stage = progress_stages[2]
        elif elapsed < 8:
            current_stage = progress_stages[3]
        elif elapsed < 10:
            current_stage = progress_stages[4]
        else:
            current_stage = progress_stages[5]
        
        # Add feature matching details
        feature_matches = []
        if current_stage["step"] >= 3:
            feature_matches = [
                {"feature": "Eye Distance", "similarity": min(95, 70 + current_stage["step"] * 5)},
                {"feature": "Nose Shape", "similarity": min(87, 60 + current_stage["step"] * 6)},
                {"feature": "Face Contour", "similarity": min(92, 65 + current_stage["step"] * 5)},
                {"feature": "Mouth Shape", "similarity": min(78, 55 + current_stage["step"] * 4)}
            ]
        
        return jsonify({
            "session_id": session_id,
            "status": "processing",
            "current_stage": current_stage,
            "all_stages": progress_stages,
            "feature_matches": feature_matches,
            "overall_similarity": min(85, 40 + current_stage["step"] * 9),
            "is_complete": current_stage["step"] == 6
        }), 200
        
    except Exception as e:
        print(f"Progress error: {e}")
        return jsonify({"error": str(e)}), 400

@main.route('/api/photo-match/results/<session_id>', methods=['GET'])
def get_matching_results(session_id):
    """Get final matching results"""
    try:
        print(f"Results request for session: {session_id}")
        
        # Simulate final results
        results = {
            "session_id": session_id,
            "status": "completed",
            "overall_similarity": 87,
            "confidence_score": 92,
            "match_decision": "HIGH_MATCH",  # HIGH_MATCH, MEDIUM_MATCH, LOW_MATCH, NO_MATCH
            "feature_analysis": [
                {"feature": "Eye Distance", "similarity": 95, "importance": "high"},
                {"feature": "Nose Shape", "similarity": 87, "importance": "medium"},
                {"feature": "Face Contour", "similarity": 92, "importance": "high"},
                {"feature": "Mouth Shape", "similarity": 78, "importance": "medium"},
                {"feature": "Facial Proportions", "similarity": 85, "importance": "high"}
            ],
            "recommendation": "Strong match detected. Recommended to contact the finder.",
            "processing_time": "8.2 seconds"
        }
        
        return jsonify(results), 200
        
    except Exception as e:
        print(f"Results error: {e}")
        return jsonify({"error": str(e)}), 400

@main.route('/api/photo-match/live', methods=['POST'])
def live_photo_matching():
    """WebSocket-like endpoint for live matching updates"""
    try:
        data = request.json
        lost_photo = data.get('lost_photo')
        found_photo = data.get('found_photo')
        
        if not lost_photo or not found_photo:
            return jsonify({"error": "Both photos are required"}), 400
        
        def generate_updates():
            """Generator function for live updates"""
            stages = [
                {"step": "upload", "progress": 0, "message": "Starting photo analysis..."},
                {"step": "face_detection", "progress": 20, "message": "Detecting faces in both photos"},
                {"step": "landmark_analysis", "progress": 40, "message": "Analyzing facial landmarks"},
                {"step": "feature_extraction", "progress": 60, "message": "Extracting unique features"},
                {"step": "similarity_calculation", "progress": 80, "message": "Calculating match probability"},
                {"step": "complete", "progress": 100, "message": "Analysis complete"}
            ]
            
            for stage in stages:
                # Simulate processing time
                time.sleep(1.5)
                
                # Add feature matches in later stages
                features = []
                if stage["progress"] > 30:
                    features = [
                        f"Eyes: {min(95, stage['progress'] + 50)}% match",
                        f"Nose: {min(87, stage['progress'] + 40)}% match",
                        f"Face shape: {min(92, stage['progress'] + 45)}% match"
                    ]
                
                yield json.dumps({
                    "type": "progress_update",
                    "data": {
                        **stage,
                        "features": features,
                        "current_similarity": min(85, stage["progress"] + 30)
                    }
                }) + "\n"
        
        # For real implementation, you'd use Server-Sent Events or WebSockets
        return jsonify({
            "message": "Live matching started", 
            "session_id": f"live_{int(time.time())}",
            "use_progress_endpoint": True  # Fallback if SSE not supported
        }), 200
        
    except Exception as e:
        print(f"Live matching error: {e}")
        return jsonify({"error": str(e)}), 400

# ========== ADD SOCKETIO EVENT HANDLERS ==========

def register_socket_events(socketio):
    """Register all SocketIO event handlers - CALL THIS FROM __init__.py"""
    
    @socketio.on('connect')
    def handle_connect():
        print('🟢 Client connected to photo matching service')
        emit('connection_status', {
            'status': 'connected', 
            'message': 'Ready for real-time photo matching'
        })
    
    @socketio.on('disconnect')
    def handle_disconnect():
        print('🔴 Client disconnected from photo matching')
    
    @socketio.on('start_realtime_matching')
    def handle_realtime_matching(data):
        """Handle real-time photo matching via WebSocket"""
        try:
            print(f"🎯 Starting real-time matching: {data}")
            
            lost_photo = data.get('lost_photo')
            found_photo = data.get('found_photo')
            session_id = data.get('session_id', f"realtime_{int(time.time())}")
            
            if not lost_photo or not found_photo:
                emit('matching_error', {
                    'session_id': session_id,
                    'error': 'Both lost_photo and found_photo are required'
                })
                return
            
            # Send initial confirmation
            emit('matching_started', {
                'session_id': session_id,
                'message': 'Real-time photo matching process started',
                'timestamp': time.time()
            })
            
            # Real-time matching process with detailed updates
            stages = [
                {"step": 1, "progress": 15, "message": "📤 Uploading and validating photos...", "icon": "📤"},
                {"step": 2, "progress": 30, "message": "👁️ Detecting faces in both images...", "icon": "👁️"},
                {"step": 3, "progress": 45, "message": "📍 Analyzing facial landmarks...", "icon": "📍"},
                {"step": 4, "progress": 60, "message": "🔍 Extracting feature vectors...", "icon": "🔍"},
                {"step": 5, "progress": 75, "message": "📊 Comparing feature sets...", "icon": "📊"},
                {"step": 6, "progress": 90, "message": "🎯 Calculating similarity scores...", "icon": "🎯"},
                {"step": 7, "progress": 100, "message": "✅ Finalizing results...", "icon": "✅"}
            ]
            
            for stage in stages:
                # Send detailed progress update
                emit('matching_progress', {
                    'session_id': session_id,
                    'step': stage['step'],
                    'progress': stage['progress'],
                    'message': stage['message'],
                    'icon': stage['icon'],
                    'features': get_realtime_feature_matches(stage['step']),
                    'current_similarity': calculate_realtime_similarity(stage['progress']),
                    'timestamp': time.time()
                })
                
                # Simulate processing time (shorter for real-time)
                time.sleep(1.2)
            
            # Send comprehensive final results
            emit('matching_complete', {
                'session_id': session_id,
                'overall_similarity': 87,
                'confidence_score': 92,
                'match_decision': 'HIGH_MATCH',
                'match_level': 'strong',
                'feature_analysis': [
                    {'feature': 'Eye Distance', 'similarity': 95, 'importance': 'high', 'status': 'excellent'},
                    {'feature': 'Nose Shape', 'similarity': 87, 'importance': 'medium', 'status': 'good'},
                    {'feature': 'Face Contour', 'similarity': 92, 'importance': 'high', 'status': 'excellent'},
                    {'feature': 'Mouth Shape', 'similarity': 78, 'importance': 'medium', 'status': 'good'},
                    {'feature': 'Facial Proportions', 'similarity': 85, 'importance': 'high', 'status': 'good'}
                ],
                'recommendation': 'Strong match detected with 87% similarity. High confidence of 92%. Recommended to contact the finder.',
                'processing_time': f'{len(stages) * 1.2:.1f} seconds',
                'timestamp': time.time()
            })
            
            print(f"✅ Matching completed for session: {session_id}")
            
        except Exception as e:
            print(f"❌ Matching error: {e}")
            emit('matching_error', {
                'session_id': data.get('session_id', 'unknown'),
                'error': f'Matching process failed: {str(e)}',
                'timestamp': time.time()
            })
    
    @socketio.on('request_match_status')
    def handle_status_request(data):
        """Handle status requests for existing sessions"""
        session_id = data.get('session_id')
        emit('match_status_response', {
            'session_id': session_id,
            'status': 'processing',
            'message': 'Session is active'
        })

def get_realtime_feature_matches(step):
    """Generate real-time feature matches with detailed progress"""
    features = []
    
    if step >= 2:
        eye_progress = min(100, 20 + step * 12)
        features.append({
            'feature': 'Face Detection', 
            'progress': eye_progress,
            'status': 'completed' if eye_progress >= 100 else 'processing'
        })
    
    if step >= 3:
        landmark_progress = min(100, 10 + step * 15)
        features.append({
            'feature': 'Landmark Analysis', 
            'progress': landmark_progress,
            'status': 'completed' if landmark_progress >= 100 else 'processing'
        })
    
    if step >= 4:
        feature_progress = min(100, 5 + step * 18)
        features.append({
            'feature': 'Feature Extraction', 
            'progress': feature_progress,
            'status': 'completed' if feature_progress >= 100 else 'processing'
        })
    
    if step >= 5:
        similarity_progress = min(100, step * 20)
        features.append({
            'feature': 'Similarity Calculation', 
            'progress': similarity_progress,
            'status': 'completed' if similarity_progress >= 100 else 'processing'
        })
    
    return features

def calculate_realtime_similarity(progress):
    """Calculate simulated similarity based on progress for real-time updates"""
    base_similarity = progress * 0.7
    variation = random.uniform(-5, 10)  # Add some realistic variation
    return min(95, base_similarity + variation)

# ---- helpers ----
def _parse_date(value):
    from datetime import datetime
    if not value:
        return None
    # try ISO or YYYY-MM-DD
    for fmt in ('%Y-%m-%d', '%Y-%m-%dT%H:%M:%S', '%Y-%m-%dT%H:%M:%S.%fZ'):
        try:
            return datetime.strptime(value, fmt)
        except Exception:
            continue
    return None


def _lost_item_dict(i: LostItem):
    return {
        'id': i.id,
        'user_id': i.user_id,
        'title': i.title,
        'description': i.description,
        'category': i.category,
        'location_lost': i.location_lost,
        'date_lost': i.date_lost.isoformat() if i.date_lost else None,
        'image_path': i.image_path,
        'image_features': i.image_features,
        'is_found': i.is_found,
        'created_at': i.created_at.isoformat() if i.created_at else None,
    }


def _found_item_dict(i: FoundItem):
    return {
        'id': i.id,
        'user_id': i.user_id,
        'title': i.title,
        'description': i.description,
        'category': i.category,
        'location_found': i.location_found,
        'date_found': i.date_found.isoformat() if i.date_found else None,
        'image_path': i.image_path,
        'image_features': i.image_features,
        'created_at': i.created_at.isoformat() if i.created_at else None,
    }

def _save_image_if_data_url(image_input: str):
    """Save a base64 data URL to static/uploads and return '/static/uploads/..' path.
    If input is empty or already a URL/path, return it (or empty)."""
    try:
        if not image_input or not isinstance(image_input, str):
            return ''
        if image_input.startswith('data:image/') and ';base64,' in image_input:
            header, b64data = image_input.split(',', 1)
            # determine extension
            ext = 'png'
            try:
                mime = header.split(';')[0].split(':', 1)[1]
                ext = (mime.split('/')[-1] or 'png').lower()
                if ext not in ('png', 'jpg', 'jpeg', 'webp'): ext = 'png'
            except Exception:
                pass
            binary = base64.b64decode(b64data)
            # Prefer the Flask static folder
            try:
                static_folder = current_app.static_folder
            except Exception:
                static_folder = os.path.join(os.path.dirname(__file__), 'static')
            uploads_dir = os.path.join(static_folder, 'uploads')
            os.makedirs(uploads_dir, exist_ok=True)
            fname = f"upload_{int(datetime.utcnow().timestamp()*1000)}_{random.randint(1000,9999)}.{ext}"
            fpath = os.path.join(uploads_dir, fname)
            with open(fpath, 'wb') as f:
                f.write(binary)
            return f"/static/uploads/{fname}"
        return image_input
    except Exception as e:
        print(f"Image save failed: {e}")
        return ''


@main.route('/api/uploads/<path:filename>')
def serve_uploaded_image(filename):
    """Serve uploaded images from either app static/uploads or legacy backend/static/uploads."""
    # First try the app's static folder
    try:
        app_uploads = os.path.join(current_app.static_folder, 'uploads')
        fpath = os.path.join(app_uploads, filename)
        if os.path.isfile(fpath):
            return send_from_directory(app_uploads, filename)
    except Exception:
        pass
    # Fallback legacy location
    legacy_uploads = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'uploads')
    if os.path.isfile(os.path.join(legacy_uploads, filename)):
        return send_from_directory(legacy_uploads, filename)
    return jsonify({'error': 'File not found'}), 404

@main.route('/api/lost-items', methods=['POST'])
def create_lost_item():
    try:
        data = request.json or {}
        title = data.get('title') or data.get('name')
        if not title:
            return jsonify({'error': 'title/name is required'}), 400
        user_id = data.get('user_id')
        if not user_id:
            return jsonify({'error': 'user_id is required'}), 400
        image_input = data.get('image_path') or data.get('image') or ''
        image_path = _save_image_if_data_url(image_input)
        item = LostItem(
            user_id=user_id,
            title=title,
            description=data.get('description', ''),
            category=data.get('category', ''),
            location_lost=data.get('location_lost') or data.get('location') or '',
            date_lost=_parse_date(data.get('date_lost') or data.get('date')),
            image_path=image_path,
            image_features=data.get('image_features') or None,
        )
        db.session.add(item)
        db.session.commit()
        return jsonify({'message': 'Lost item created', 'item': _lost_item_dict(item)}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@main.route('/api/lost-items', methods=['GET'])
def get_lost_items():
    try:
        items = LostItem.query.order_by(LostItem.created_at.desc()).all()
        return jsonify({'items': [_lost_item_dict(i) for i in items]}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@main.route('/api/lost-items/<int:item_id>', methods=['GET'])
def get_lost_item(item_id):
    try:
        item = LostItem.query.get(item_id)
        if not item:
            return jsonify({'error': 'Lost item not found'}), 404
        return jsonify({'item': _lost_item_dict(item)}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@main.route('/api/found-items', methods=['POST'])
def create_found_item():
    try:
        data = request.json or {}
        title = data.get('title') or data.get('name')
        if not title:
            return jsonify({'error': 'title/name is required'}), 400
        user_id = data.get('user_id')
        if not user_id:
            return jsonify({'error': 'user_id is required'}), 400
        image_input = data.get('image_path') or data.get('image') or ''
        image_path = _save_image_if_data_url(image_input)
        item = FoundItem(
            user_id=user_id,
            title=title,
            description=data.get('description', ''),
            category=data.get('category', ''),
            location_found=data.get('location_found') or data.get('location') or '',
            date_found=_parse_date(data.get('date_found') or data.get('date')),
            image_path=image_path,
            image_features=data.get('image_features') or None,
        )
        db.session.add(item)
        db.session.commit()
        return jsonify({'message': 'Found item created', 'item': _found_item_dict(item)}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@main.route('/api/found-items', methods=['GET'])
def get_found_items():
    try:
        items = FoundItem.query.order_by(FoundItem.created_at.desc()).all()
        return jsonify({'items': [_found_item_dict(i) for i in items]}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@main.route('/api/found-items/<int:item_id>', methods=['GET'])
def get_found_item(item_id):
    try:
        item = FoundItem.query.get(item_id)
        if not item:
            return jsonify({'error': 'Found item not found'}), 404
        return jsonify({'item': _found_item_dict(item)}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@main.route('/api/search/matches', methods=['POST'])
def search_matches():
    return jsonify({'matches': []})

print("=== ALL ROUTES LOADED ===")
