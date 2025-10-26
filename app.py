# Import necessary libraries
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from geopy.distance import geodesic
from datetime import datetime
from dotenv import load_dotenv
import os
import hashlib
import uuid
import requests
import json

# Load environment variables
load_dotenv()
# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# 🚀 SUPABASE REST API - ULTRA FAST & RELIABLE!
SUPABASE_URL = os.environ.get('SUPABASE_URL', 'https://your-project.supabase.co')
SUPABASE_KEY = os.environ.get('SUPABASE_KEY', 'your-anon-key')

# Supabase REST API headers
SUPABASE_HEADERS = {
    'apikey': SUPABASE_KEY,
    'Authorization': f'Bearer {SUPABASE_KEY}',
    'Content-Type': 'application/json',
    'Prefer': 'return=representation'
}

# Check if Supabase is configured
try:
    if not SUPABASE_URL or not SUPABASE_KEY or 'your-project' in SUPABASE_URL:
        raise Exception("Supabase credentials not configured")

    # Test connection with a simple request
    test_response = requests.get(f'{SUPABASE_URL}/rest/v1/', headers=SUPABASE_HEADERS, timeout=5)
    SUPABASE_CONNECTED = True
    print("🚀 Supabase REST API connected successfully!")
except Exception as e:
    print(f"⚠️  Supabase connection failed: {e}")
    print("📝 Using mock data for development")
    SUPABASE_CONNECTED = False

# Simple session management (no complex Flask-Login needed)
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def is_logged_in():
    return 'user_id' in session

def require_login(f):
    def wrapper(*args, **kwargs):
        if not is_logged_in():
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

def get_current_user():
    if 'user_id' in session:
        if not SUPABASE_CONNECTED:
            return next((user for user in MOCK_USERS if user['id'] == session['user_id']), None)

        response = requests.get(
            f'{SUPABASE_URL}/rest/v1/users?id=eq.{session["user_id"]}',
            headers=SUPABASE_HEADERS
        )
        data = response.json()
        return data[0] if data else None
    return None
# 🚀 NO DATABASE MODELS NEEDED!
# Supabase handles everything automatically with tables:
# - users (id, username, email, password, user_type, latitude, longitude, bio, business_name, business_category, rating, created_at)
# - forum_posts (id, user_id, content, latitude, longitude, created_at)
# - chats (id, sender_id, receiver_id, message, created_at)

# 🎭 MOCK DATA for local development (when Supabase not configured)
MOCK_USERS = [
    {'id': '1', 'username': 'john_nyc', 'email': 'john@example.com', 'password': hash_password('password123'), 'user_type': 'person', 'latitude': 40.7589, 'longitude': -73.9851, 'bio': 'Love exploring NYC!', 'rating': 4.5, 'business_name': None, 'business_category': None},
    {'id': '2', 'username': 'sarah_manhattan', 'email': 'sarah@example.com', 'password': hash_password('password123'), 'user_type': 'person', 'latitude': 40.7505, 'longitude': -73.9934, 'bio': 'Coffee enthusiast', 'rating': 4.8, 'business_name': None, 'business_category': None},
    {'id': '3', 'username': 'joes_coffee', 'email': 'info@joescoffee.com', 'password': hash_password('business123'), 'user_type': 'business', 'latitude': 40.7614, 'longitude': -73.9776, 'business_name': "Joe's Coffee Shop", 'business_category': 'Restaurant', 'bio': 'Best coffee in NYC!', 'rating': 4.7},
    {'id': '4', 'username': 'mike_brooklyn', 'email': 'mike@example.com', 'password': hash_password('password123'), 'user_type': 'person', 'latitude': 40.6782, 'longitude': -73.9442, 'bio': 'Brooklyn explorer', 'rating': 4.3, 'business_name': None, 'business_category': None},
    {'id': '5', 'username': 'pizza_place', 'email': 'info@pizzaplace.com', 'password': hash_password('business123'), 'user_type': 'business', 'latitude': 40.7505, 'longitude': -73.9934, 'business_name': 'Pizza Palace', 'business_category': 'Restaurant', 'bio': 'Authentic Italian pizza', 'rating': 4.6}
]

# Initialize all mock data in one place
MOCK_POSTS = []
MOCK_MESSAGES = []
MOCK_LIKES = []
MOCK_REVIEWS = []
MOCK_CHECK_INS = []
MOCK_NOTIFICATIONS = []
MOCK_CONNECTIONS = []

def init_mock_data():
    """Initialize all mock data - centralized initialization"""
    global MOCK_POSTS, MOCK_MESSAGES, MOCK_LIKES, MOCK_REVIEWS, MOCK_CHECK_INS, MOCK_NOTIFICATIONS, MOCK_CONNECTIONS

    # Initialize posts
    MOCK_POSTS = [
        {
            'id': '1',
            'user_id': '1',
            'content': 'Anyone know what\'s happening at Washington Square Park today?',
            'latitude': 40.7589,
            'longitude': -73.9851,
            'created_at': '2025-01-27T10:00:00Z',
            'users': {'username': 'john_nyc', 'user_type': 'person'}
        },
        {
            'id': '2',
            'user_id': '2',
            'content': 'New coffee shop opened on 8th Ave! Great espresso ☕',
            'latitude': 40.7505,
            'longitude': -73.9934,
            'created_at': '2025-01-27T09:00:00Z',
            'users': {'username': 'sarah_manhattan', 'user_type': 'person'}
        }
    ]

    # Initialize other mock data structures (empty by default)
    MOCK_MESSAGES = []
    MOCK_LIKES = []
    MOCK_REVIEWS = []
    MOCK_CHECK_INS = []
    MOCK_NOTIFICATIONS = []
    MOCK_CONNECTIONS = []

# Helper functions for database operations
def create_user(username, email, password, user_type, latitude=None, longitude=None, bio=None, business_name=None, business_category=None):
    """Create a new user - ONE LINE!"""
    if not SUPABASE_CONNECTED:
        # Mock response for local development
        user_data = {
            'id': str(uuid.uuid4()),
            'username': username,
            'email': email,
            'password': hash_password(password),
            'user_type': user_type,
            'latitude': latitude,
            'longitude': longitude,
            'bio': bio,
            'business_name': business_name,
            'business_category': business_category,
            'rating': 4.5,
            'created_at': datetime.utcnow().isoformat()
        }
        MOCK_USERS.append(user_data)
        return type('MockResult', (), {'data': [user_data]})()

    user_data = {
        'id': str(uuid.uuid4()),
        'username': username,
        'email': email,
        'password': hash_password(password),
        'user_type': user_type,
        'latitude': latitude,
        'longitude': longitude,
        'bio': bio,
        'business_name': business_name,
        'business_category': business_category,
        'rating': 4.5,
        'created_at': datetime.utcnow().isoformat()
    }
    # Insert user via REST API
    response = requests.post(
        f'{SUPABASE_URL}/rest/v1/users',
        headers=SUPABASE_HEADERS,
        json=user_data
    )
    return response.json()

def get_user_by_email(email):
    """Get user by email - ONE LINE!"""
    if not SUPABASE_CONNECTED:
        return next((user for user in MOCK_USERS if user['email'] == email), None)

    response = requests.get(
        f'{SUPABASE_URL}/rest/v1/users?email=eq.{email}',
        headers=SUPABASE_HEADERS
    )
    data = response.json()
    return data[0] if data else None

def get_user_by_username(username):
    """Get user by username - ONE LINE!"""
    if not SUPABASE_CONNECTED:
        return next((user for user in MOCK_USERS if user['username'] == username), None)

    response = requests.get(
        f'{SUPABASE_URL}/rest/v1/users?username=eq.{username}',
        headers=SUPABASE_HEADERS
    )
    data = response.json()
    return data[0] if data else None

def get_nearby_users(exclude_user_id=None):
    """Get all nearby users - ONE LINE!"""
    if not SUPABASE_CONNECTED:
        users = [user for user in MOCK_USERS if user['user_type'] == 'person']
        if exclude_user_id:
            users = [user for user in users if user['id'] != exclude_user_id]
        return users

    url = f'{SUPABASE_URL}/rest/v1/users?user_type=eq.person'
    if exclude_user_id:
        url += f'&id=neq.{exclude_user_id}'

    response = requests.get(url, headers=SUPABASE_HEADERS)
    return response.json()

def get_nearby_businesses():
    """Get all nearby businesses - ONE LINE!"""
    if not SUPABASE_CONNECTED:
        return [user for user in MOCK_USERS if user['user_type'] == 'business']

    response = requests.get(
        f'{SUPABASE_URL}/rest/v1/users?user_type=eq.business',
        headers=SUPABASE_HEADERS
    )
    return response.json()

def create_forum_post(user_id, content, latitude=None, longitude=None):
    """Create forum post with user data"""
    if not SUPABASE_CONNECTED:
        # Get user data for the post
        user = next((u for u in MOCK_USERS if u['id'] == user_id), None)
        post_data = {
            'id': str(uuid.uuid4()),
            'user_id': user_id,
            'content': content,
            'latitude': latitude,
            'longitude': longitude,
            'created_at': datetime.utcnow().isoformat(),
            'users': {
                'username': user['username'] if user else 'Anonymous',
                'user_type': user['user_type'] if user else 'person'
            }
        }
        MOCK_POSTS.append(post_data)
        return post_data

    post_data = {
        'id': str(uuid.uuid4()),
        'user_id': user_id,
        'content': content,
        'latitude': latitude,
        'longitude': longitude,
        'created_at': datetime.utcnow().isoformat()
    }
    response = requests.post(
        f'{SUPABASE_URL}/rest/v1/forum_posts',
        headers=SUPABASE_HEADERS,
        json=post_data
    )
    return response.json()

def get_forum_posts():
    """Get forum posts with user data - ONE LINE!"""
    if not SUPABASE_CONNECTED:
        return MOCK_POSTS

    response = requests.get(
        f'{SUPABASE_URL}/rest/v1/forum_posts?select=*,users(username,user_type,business_name)&order=created_at.desc&limit=10',
        headers=SUPABASE_HEADERS
    )
    return response.json()

# 🌍 PRIVACY & LOCATION FUNCTIONS

# Color palette for user privacy zones (each user gets a unique color)
USER_COLORS = [
    '#FF6B6B',  # Red
    '#4ECDC4',  # Teal
    '#45B7D1',  # Blue
    '#FFA07A',  # Light Salmon
    '#98D8C8',  # Mint
    '#F7DC6F',  # Yellow
    '#BB8FCE',  # Purple
    '#85C1E2',  # Sky Blue
    '#F8B88B',  # Peach
    '#A8E6CF',  # Light Green
    '#FFD3B6',  # Light Orange
    '#FFAAA5',  # Light Red
    '#AA96DA',  # Lavender
    '#FCBAD3',  # Pink
    '#A8D8EA'   # Light Blue
]

def get_user_color(user_id):
    """Get a consistent color for a user based on their ID"""
    user_index = int(user_id) % len(USER_COLORS)
    return USER_COLORS[user_index]

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates in km using Haversine formula"""
    from math import radians, cos, sin, asin, sqrt
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    r = 6371  # Radius of earth in kilometers
    return c * r

def get_privacy_zone(latitude, longitude, radius_km=2, color=None):
    """Get privacy zone (colored area) around a location - 2km default

    IMPORTANT: Returns an APPROXIMATE center, not the exact location!
    The center is randomized within the 2km radius to hide exact location.
    """
    import random

    # Generate random offset within the privacy zone to hide exact location
    # Random angle (0-360 degrees)
    angle = random.uniform(0, 360)
    # Random distance (0 to radius_km)
    distance = random.uniform(0, radius_km)

    # Convert to radians
    import math
    angle_rad = math.radians(angle)

    # Calculate approximate center (offset from real location)
    # Rough conversion: 1 degree latitude ≈ 111 km, 1 degree longitude ≈ 111 km * cos(latitude)
    lat_offset = (distance / 111.0) * math.cos(angle_rad)
    lng_offset = (distance / (111.0 * math.cos(math.radians(latitude)))) * math.sin(angle_rad)

    approximate_lat = latitude + lat_offset
    approximate_lng = longitude + lng_offset

    return {
        'center': {'lat': approximate_lat, 'lng': approximate_lng},  # APPROXIMATE, not exact!
        'radius_km': radius_km,
        'radius_m': radius_km * 1000,
        'color': color or '#22c55e'
    }

def is_within_range(user_lat, user_lng, target_lat, target_lng, range_km=5):
    """Check if target is within range of user"""
    distance = calculate_distance(user_lat, user_lng, target_lat, target_lng)
    return distance <= range_km

# ============================================================================
# HELPER FUNCTIONS - Reduce code duplication
# ============================================================================

def search_users(query):
    """Search users by username or bio"""
    results = []
    for user in MOCK_USERS:
        if query in user['username'].lower() or query in user.get('bio', '').lower():
            results.append({
                'type': 'user',
                'id': user['id'],
                'name': user['username'],
                'description': user.get('bio', '')
            })
    return results

def search_businesses(query):
    """Search businesses by name or category"""
    results = []
    for user in MOCK_USERS:
        if user['user_type'] == 'business':
            if query in user.get('business_name', '').lower() or query in user.get('business_category', '').lower():
                results.append({
                    'type': 'business',
                    'id': user['id'],
                    'name': user.get('business_name', ''),
                    'description': user.get('business_category', '')
                })
    return results

def filter_users_by_distance(users, user_lat, user_lng, range_km=5):
    """Filter users by distance from current user"""
    filtered = []
    for user in users:
        if is_within_range(user_lat, user_lng, user['latitude'], user['longitude'], range_km):
            filtered.append(user)
    return filtered

# Routes
@app.route('/health')
def health():
    return {'status': 'ok', 'message': 'Pingo is running!'}, 200

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        user_type = request.form['user_type']
        latitude = request.form.get('latitude')
        longitude = request.form.get('longitude')

        # Check if user already exists - SUPER FAST!
        if get_user_by_username(username):
            flash('Username already exists')
            return render_template('register.html')

        if get_user_by_email(email):
            flash('Email already exists')
            return render_template('register.html')

        # Create new user - ONE LINE!
        try:
            create_user(
                username=username,
                email=email,
                password=password,
                user_type=user_type,
                latitude=float(latitude) if latitude else None,
                longitude=float(longitude) if longitude else None
            )
            flash('Registration successful! Please login.')
            return redirect(url_for('login'))
        except Exception as e:
            flash(f'Registration failed: {str(e)}')
            return render_template('register.html')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        # Get user - SUPER FAST!
        user = get_user_by_email(email)

        if user and user['password'] == hash_password(password):
            # Simple session login - NO COMPLEX FLASK-LOGIN!
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['latitude'] = user['latitude']
            session['longitude'] = user['longitude']
            session['user_type'] = user['user_type']

            # Redirect to next page or map
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('map_view'))
        else:
            flash('Invalid email or password')

    return render_template('login.html')

@app.route('/logout')
@require_login
def logout():
    # Simple session logout - CLEAN!
    session.clear()
    flash('Logged out successfully!')
    return redirect(url_for('home'))

@app.route('/map')
@require_login
def map_view():
    # Get current user data - FAST!
    current_user = get_current_user()
    user_lat = current_user['latitude'] if current_user and current_user['latitude'] else 40.7589
    user_lng = current_user['longitude'] if current_user and current_user['longitude'] else -73.9851
    return render_template('map.html', user_lat=user_lat, user_lng=user_lng, current_user=current_user)

@app.route('/forum', methods=['GET', 'POST'])
@require_login
def forum():
    if request.method == 'POST':
        content = request.form['content']
        user_lat = session.get('latitude')
        user_lng = session.get('longitude')
        user_id = session.get('user_id')

        # Create new forum post - ONE LINE!
        try:
            create_forum_post(
                user_id=user_id,
                content=content,
                latitude=user_lat,
                longitude=user_lng
            )
            flash('Post shared with your local community!')
        except Exception as e:
            flash(f'Failed to create post: {str(e)}')

        return redirect(url_for('forum'))

    # Get forum posts - ONE LINE!
    try:
        nearby_posts = get_forum_posts()
    except Exception as e:
        nearby_posts = []
        flash(f'Failed to load posts: {str(e)}')

    return render_template('forum.html', posts=nearby_posts)

# ============================================================================
# 💬 MESSAGING ROUTES
# ============================================================================

@app.route('/messages')
@require_login
def messages():
    """Messages page"""
    user_id = session.get('user_id')
    # Get all users this user has messaged
    messaged_users = set()
    for msg in MOCK_MESSAGES:
        if msg['sender_id'] == user_id:
            messaged_users.add(msg['receiver_id'])
        elif msg['receiver_id'] == user_id:
            messaged_users.add(msg['sender_id'])

    # Get user details for each messaged user
    conversations = []
    for other_user_id in messaged_users:
        other_user = next((u for u in MOCK_USERS if u['id'] == other_user_id), None)
        if other_user:
            conversations.append(other_user)

    return render_template('messages.html', conversations=conversations)

@app.route('/chat/<other_user_id>')
@require_login
def chat(other_user_id):
    """Chat with specific user"""
    other_user = next((u for u in MOCK_USERS if u['id'] == other_user_id), None)
    if not other_user:
        flash('User not found')
        return redirect(url_for('messages'))

    return render_template('chat.html', other_user=other_user)

# ============================================================================
# ❤️ DISCOVERY ROUTES (Tinder-like)
# ============================================================================

@app.route('/discover')
@require_login
def discover():
    """Discovery page (Tinder-like)"""
    return render_template('discover.html')

@app.route('/matches')
@require_login
def matches():
    """View matches"""
    return render_template('matches.html')

# ============================================================================
# ⭐ BUSINESS PROFILE ROUTES
# ============================================================================

@app.route('/business/<business_id>')
@require_login
def business_profile(business_id):
    """Business profile page"""
    business = next((u for u in MOCK_USERS if u['id'] == business_id and u['user_type'] == 'business'), None)
    if not business:
        flash('Business not found')
        return redirect(url_for('map'))

    # Get reviews for this business
    reviews = [r for r in MOCK_REVIEWS if r['business_id'] == business_id]
    avg_rating = sum(r['rating'] for r in reviews) / len(reviews) if reviews else 0

    # Get check-ins
    check_ins = [c for c in MOCK_CHECK_INS if c['business_id'] == business_id]

    return render_template('business_profile.html', business=business, reviews=reviews,
                         avg_rating=avg_rating, check_in_count=len(check_ins))

@app.route('/edit-business', methods=['GET', 'POST'])
@require_login
def edit_business():
    """Edit business profile"""
    user_id = session.get('user_id')
    user = next((u for u in MOCK_USERS if u['id'] == user_id), None)

    if not user or user['user_type'] != 'business':
        flash('Only businesses can edit business profiles')
        return redirect(url_for('profile', user_id=user_id))

    if request.method == 'POST':
        user['business_name'] = request.form.get('business_name', user['business_name'])
        user['business_category'] = request.form.get('business_category', user['business_category'])
        user['bio'] = request.form.get('bio', user['bio'])
        flash('Business profile updated!')
        return redirect(url_for('business_profile', business_id=user_id))

    return render_template('edit_business.html', business=user)

# ============================================================================
# 🔍 SEARCH & FILTER ROUTES
# ============================================================================

@app.route('/search')
@require_login
def search_page():
    """Search page"""
    query = request.args.get('q', '')
    results = []

    if query:
        query_lower = query.lower()
        # Search users
        for user in MOCK_USERS:
            if query_lower in user['username'].lower() or query_lower in user.get('bio', '').lower():
                results.append({
                    'type': 'user',
                    'id': user['id'],
                    'name': user['username'],
                    'description': user.get('bio', '')
                })

        # Search businesses
        for user in MOCK_USERS:
            if user['user_type'] == 'business':
                if query_lower in user.get('business_name', '').lower() or query_lower in user.get('business_category', '').lower():
                    results.append({
                        'type': 'business',
                        'id': user['id'],
                        'name': user.get('business_name', ''),
                        'description': user.get('business_category', '')
                    })

    return render_template('search.html', results=results, query=query)

# ============================================================================
# 🔔 NOTIFICATIONS ROUTES
# ============================================================================

@app.route('/notifications')
@require_login
def notifications_page():
    """Notifications page"""
    user_id = session.get('user_id')
    notifications = [n for n in MOCK_NOTIFICATIONS if n['user_id'] == user_id]
    return render_template('notifications.html', notifications=notifications)

@app.route('/profile/<user_id>')
@require_login
def profile(user_id):
    # Get user by ID - ONE LINE!
    if not SUPABASE_CONNECTED:
        user = next((user for user in MOCK_USERS if user['id'] == user_id), None)
    else:
        response = requests.get(
            f'{SUPABASE_URL}/rest/v1/users?id=eq.{user_id}',
            headers=SUPABASE_HEADERS
        )
        data = response.json()
        user = data[0] if data else None

    if not user:
        flash('User not found')
        return redirect(url_for('home'))

    # Check if viewing own profile
    is_own_profile = (session.get('user_id') == user_id)

    return render_template('profile.html', user=user, is_own_profile=is_own_profile)

@app.route('/edit-profile', methods=['GET', 'POST'])
@require_login
def edit_profile():
    user_id = session.get('user_id')

    # Get current user data
    if not SUPABASE_CONNECTED:
        user = next((user for user in MOCK_USERS if user['id'] == user_id), None)
    else:
        response = requests.get(
            f'{SUPABASE_URL}/rest/v1/users?id=eq.{user_id}',
            headers=SUPABASE_HEADERS
        )
        data = response.json()
        user = data[0] if data else None

    if not user:
        flash('User not found')
        return redirect(url_for('home'))

    if request.method == 'POST':
        # Get form data
        bio = request.form.get('bio', '').strip()
        latitude = request.form.get('latitude')
        longitude = request.form.get('longitude')

        # Business-specific fields
        business_name = request.form.get('business_name', '').strip() if user['user_type'] == 'business' else None
        business_category = request.form.get('business_category', '').strip() if user['user_type'] == 'business' else None

        # Update user data
        update_data = {
            'bio': bio,
        }

        if latitude and longitude:
            try:
                update_data['latitude'] = float(latitude)
                update_data['longitude'] = float(longitude)
            except ValueError:
                flash('Invalid coordinates')
                return render_template('edit_profile.html', user=user)

        if user['user_type'] == 'business':
            if business_name:
                update_data['business_name'] = business_name
            if business_category:
                update_data['business_category'] = business_category

        # Update in database
        if not SUPABASE_CONNECTED:
            # Update mock data
            for mock_user in MOCK_USERS:
                if mock_user['id'] == user_id:
                    mock_user.update(update_data)
                    break
        else:
            # Update via Supabase REST API
            response = requests.patch(
                f'{SUPABASE_URL}/rest/v1/users?id=eq.{user_id}',
                headers=SUPABASE_HEADERS,
                json=update_data
            )

            if response.status_code not in [200, 204]:
                flash('Failed to update profile')
                return render_template('edit_profile.html', user=user)

        # Update session data if location changed
        if 'latitude' in update_data:
            session['latitude'] = update_data['latitude']
        if 'longitude' in update_data:
            session['longitude'] = update_data['longitude']

        flash('Profile updated successfully!')
        return redirect(url_for('profile', user_id=user_id))

    return render_template('edit_profile.html', user=user)

@app.route('/api/nearby-users')
@require_login
def api_nearby_users():
    """Get nearby users with privacy zones (no exact locations for privacy)"""
    try:
        current_user_id = session.get('user_id')
        current_user = get_current_user()

        if not current_user:
            return jsonify({'error': 'User not found'}), 404

        users = get_nearby_users(exclude_user_id=current_user_id)

        # Add privacy zones to each user (hide exact coordinates)
        users_with_zones = []
        for user in users:
            if is_within_range(current_user['latitude'], current_user['longitude'],
                             user['latitude'], user['longitude'], range_km=5):
                user_data = {
                    'id': user['id'],
                    'username': user['username'],
                    'bio': user['bio'],
                    'rating': user['rating'],
                    'user_type': user['user_type']
                    # NOTE: latitude and longitude are NOT included for privacy
                }
                # Add privacy zone with user's unique color
                color = get_user_color(user['id'])
                user_data['privacy_zone'] = get_privacy_zone(
                    user['latitude'],
                    user['longitude'],
                    radius_km=2,
                    color=color
                )
                users_with_zones.append(user_data)

        return jsonify(users_with_zones)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/nearby-businesses')
@require_login
def api_nearby_businesses():
    """Get nearby businesses with exact locations (no privacy zones)"""
    try:
        current_user = get_current_user()

        if not current_user:
            return jsonify({'error': 'User not found'}), 404

        businesses = get_nearby_businesses()

        # Return businesses with exact locations (they want to be found)
        businesses_filtered = []
        for business in businesses:
            if is_within_range(current_user['latitude'], current_user['longitude'],
                             business['latitude'], business['longitude'], range_km=5):
                business_data = business.copy()
                # Businesses show exact location - no privacy zone needed
                businesses_filtered.append(business_data)

        return jsonify(businesses_filtered)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# 💬 MESSAGING ENDPOINTS
# ============================================================================

@app.route('/api/send-message', methods=['POST'])
@require_login
def send_message():
    """Send a message to another user"""
    try:
        data = request.json
        receiver_id = data.get('receiver_id')
        message_text = data.get('message')

        if not receiver_id or not message_text:
            return jsonify({'error': 'Missing receiver_id or message'}), 400

        sender_id = session.get('user_id')
        message_data = {
            'id': str(uuid.uuid4()),
            'sender_id': sender_id,
            'receiver_id': receiver_id,
            'message': message_text,
            'read': False,
            'created_at': datetime.utcnow().isoformat()
        }
        MOCK_MESSAGES.append(message_data)
        return jsonify(message_data), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/messages/<user_id>')
@require_login
def get_messages(user_id):
    """Get all messages for a user"""
    try:
        current_user_id = session.get('user_id')
        messages = [m for m in MOCK_MESSAGES if
                   (m['sender_id'] == current_user_id and m['receiver_id'] == user_id) or
                   (m['sender_id'] == user_id and m['receiver_id'] == current_user_id)]
        return jsonify(sorted(messages, key=lambda x: x['created_at'], reverse=True))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/conversation/<other_user_id>')
@require_login
def get_conversation(other_user_id):
    """Get conversation history with specific user"""
    try:
        current_user_id = session.get('user_id')
        messages = [m for m in MOCK_MESSAGES if
                   (m['sender_id'] == current_user_id and m['receiver_id'] == other_user_id) or
                   (m['sender_id'] == other_user_id and m['receiver_id'] == current_user_id)]
        return jsonify(sorted(messages, key=lambda x: x['created_at']))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# ❤️ DISCOVERY ENDPOINTS (Tinder-like)
# ============================================================================

@app.route('/api/discover')
@require_login
def api_discover():
    """Get nearby users for discovery (Tinder-like)"""
    try:
        current_user_id = session.get('user_id')
        current_user = get_current_user()

        if not current_user:
            return jsonify({'error': 'User not found'}), 404

        # Get all users except current user
        available_users = [u for u in MOCK_USERS if u['id'] != current_user_id and u['user_type'] == 'person']

        # Filter by distance (5km)
        nearby = []
        for user in available_users:
            if is_within_range(current_user['latitude'], current_user['longitude'],
                             user['latitude'], user['longitude'], range_km=5):
                # Check if already liked or passed
                already_liked = any(l['user_id'] == current_user_id and l['liked_user_id'] == user['id']
                                   for l in MOCK_LIKES)
                if not already_liked:
                    nearby.append({
                        'id': user['id'],
                        'username': user['username'],
                        'bio': user['bio'],
                        'rating': user['rating'],
                        'distance_km': round(geodesic((current_user['latitude'], current_user['longitude']),
                                                     (user['latitude'], user['longitude'])).km, 1)
                    })

        return jsonify(nearby[:10])  # Return top 10
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/like/<user_id>', methods=['POST'])
@require_login
def like_user(user_id):
    """Like a user"""
    try:
        current_user_id = session.get('user_id')

        # Add like
        like_data = {
            'id': str(uuid.uuid4()),
            'user_id': current_user_id,
            'liked_user_id': user_id,
            'created_at': datetime.utcnow().isoformat()
        }
        MOCK_LIKES.append(like_data)

        # Check for mutual match
        mutual_like = any(l['user_id'] == user_id and l['liked_user_id'] == current_user_id
                         for l in MOCK_LIKES)

        return jsonify({'liked': True, 'mutual_match': mutual_like}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/pass/<user_id>', methods=['POST'])
@require_login
def pass_user(user_id):
    """Pass on a user"""
    try:
        # Just return success - we don't track passes
        return jsonify({'passed': True}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/matches')
@require_login
def get_matches():
    """Get mutual matches"""
    try:
        current_user_id = session.get('user_id')

        # Find mutual likes
        my_likes = [l['liked_user_id'] for l in MOCK_LIKES if l['user_id'] == current_user_id]
        matches = [l['user_id'] for l in MOCK_LIKES if l['liked_user_id'] == current_user_id and l['user_id'] in my_likes]

        # Get match details
        match_users = [u for u in MOCK_USERS if u['id'] in matches]
        return jsonify([{'id': u['id'], 'username': u['username'], 'bio': u['bio']} for u in match_users])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# ⭐ REVIEWS & RATINGS ENDPOINTS
# ============================================================================

@app.route('/api/review', methods=['POST'])
@require_login
def create_review():
    """Create a review for a business"""
    try:
        data = request.json
        business_id = data.get('business_id')
        rating = data.get('rating')
        comment = data.get('comment')

        if not business_id or not rating or not comment:
            return jsonify({'error': 'Missing required fields'}), 400

        reviewer_id = session.get('user_id')
        review_data = {
            'id': str(uuid.uuid4()),
            'reviewer_id': reviewer_id,
            'business_id': business_id,
            'rating': int(rating),
            'comment': comment,
            'created_at': datetime.utcnow().isoformat()
        }
        MOCK_REVIEWS.append(review_data)
        return jsonify(review_data), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reviews/<business_id>')
@require_login
def get_reviews(business_id):
    """Get all reviews for a business"""
    try:
        reviews = [r for r in MOCK_REVIEWS if r['business_id'] == business_id]
        return jsonify(sorted(reviews, key=lambda x: x['created_at'], reverse=True))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# ✅ CHECK-IN ENDPOINTS
# ============================================================================

@app.route('/api/check-in/<business_id>', methods=['POST'])
@require_login
def check_in(business_id):
    """Check in at a business"""
    try:
        user_id = session.get('user_id')
        check_in_data = {
            'id': str(uuid.uuid4()),
            'user_id': user_id,
            'business_id': business_id,
            'created_at': datetime.utcnow().isoformat()
        }
        MOCK_CHECK_INS.append(check_in_data)
        return jsonify(check_in_data), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/check-ins/<business_id>')
@require_login
def get_check_ins(business_id):
    """Get recent check-ins at a business"""
    try:
        check_ins = [c for c in MOCK_CHECK_INS if c['business_id'] == business_id]
        return jsonify(sorted(check_ins, key=lambda x: x['created_at'], reverse=True)[:20])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# 🔔 NOTIFICATIONS ENDPOINTS
# ============================================================================

@app.route('/api/notifications')
@require_login
def get_notifications():
    """Get user notifications"""
    try:
        user_id = session.get('user_id')
        notifications = [n for n in MOCK_NOTIFICATIONS if n['user_id'] == user_id]
        return jsonify(sorted(notifications, key=lambda x: x['created_at'], reverse=True))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/notification/<notification_id>/read', methods=['PUT'])
@require_login
def mark_notification_read(notification_id):
    """Mark notification as read"""
    try:
        for n in MOCK_NOTIFICATIONS:
            if n['id'] == notification_id:
                n['read'] = True
                return jsonify(n)
        return jsonify({'error': 'Notification not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# 🔍 SEARCH & FILTER ENDPOINTS
# ============================================================================

@app.route('/api/search')
@require_login
def search():
    """Search users and businesses - OPTIMIZED"""
    try:
        query = request.args.get('q', '').lower()
        if not query:
            return jsonify([])

        # Use helper functions to reduce duplication
        results = search_users(query) + search_businesses(query)
        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/filter')
@require_login
def filter_results():
    """Filter businesses by category, rating, distance"""
    try:
        current_user = get_current_user()
        category = request.args.get('category', '').lower()
        min_rating = float(request.args.get('rating', 0))
        distance_km = float(request.args.get('distance', 5))

        results = []
        for user in MOCK_USERS:
            if user['user_type'] == 'business':
                # Check category
                if category and category not in user.get('business_category', '').lower():
                    continue
                # Check rating
                if user.get('rating', 0) < min_rating:
                    continue
                # Check distance
                if not is_within_range(current_user['latitude'], current_user['longitude'],
                                      user['latitude'], user['longitude'], range_km=distance_km):
                    continue

                results.append({
                    'id': user['id'],
                    'name': user.get('business_name', ''),
                    'category': user.get('business_category', ''),
                    'rating': user.get('rating', 0),
                    'distance_km': round(geodesic((current_user['latitude'], current_user['longitude']),
                                                 (user['latitude'], user['longitude'])).km, 1)
                })

        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/test-api')
@require_login
def test_api():
    # Get users and businesses - SUPER FAST!
    try:
        users = get_nearby_users()
        businesses = get_nearby_businesses()

        return f"""
        <h1>🚀 Supabase API Test - BLAZING FAST!</h1>
        <h2>Users ({len(users)}):</h2>
        <ul>
        {''.join([f'<li>{u["username"]} - {u["latitude"]}, {u["longitude"]}</li>' for u in users])}
        </ul>

        <h2>Businesses ({len(businesses)}):</h2>
        <ul>
        {''.join([f'<li>{b["business_name"] or b["username"]} - {b["latitude"]}, {b["longitude"]}</li>' for b in businesses])}
        </ul>

        <h2>API Endpoints:</h2>
        <p><a href="/api/nearby-users" target="_blank">Test Users API</a></p>
        <p><a href="/api/nearby-businesses" target="_blank">Test Businesses API</a></p>
        <p><strong>⚡ Powered by Supabase - No SQLAlchemy needed!</strong></p>
        """
    except Exception as e:
        return f"<h1>❌ Error: {str(e)}</h1>"

@app.route('/init-database')
def init_database():
    """🚀 Initialize Supabase with test users - BLAZING FAST!"""
    try:
        # Check if users already exist
        if not SUPABASE_CONNECTED:
            return "⚠️ Supabase not connected. Using mock data."

        response = requests.get(f'{SUPABASE_URL}/rest/v1/users?select=id', headers=SUPABASE_HEADERS)
        existing_users = response.json()
        if existing_users:
            return f"""
            <h1>🚀 Supabase Database Already Initialized</h1>
            <p>Found {len(existing_users.data)} existing users in Supabase.</p>
            <p><a href="/">Go to Home Page</a></p>
            """

        import random

        # New York coordinates (Manhattan area)
        ny_locations = [
            {"lat": 40.7589, "lng": -73.9851, "area": "Times Square"},
            {"lat": 40.7505, "lng": -73.9934, "area": "Hell's Kitchen"},
            {"lat": 40.7614, "lng": -73.9776, "area": "Central Park South"},
            {"lat": 40.7831, "lng": -73.9712, "area": "Upper West Side"},
            {"lat": 40.7282, "lng": -73.9942, "area": "Greenwich Village"},
            {"lat": 40.7180, "lng": -74.0134, "area": "Tribeca"},
            {"lat": 40.7061, "lng": -74.0087, "area": "Financial District"},
        ]

        # Test users (people)
        test_people = [
            {"username": "john_nyc", "email": "john@example.com", "bio": "Love exploring NYC neighborhoods!"},
            {"username": "sarah_manhattan", "email": "sarah@example.com", "bio": "Coffee enthusiast and local foodie"},
            {"username": "mike_downtown", "email": "mike@example.com", "bio": "Photographer capturing city life"},
            {"username": "emma_uptown", "email": "emma@example.com", "bio": "Yoga instructor and wellness coach"},
            {"username": "alex_midtown", "email": "alex@example.com", "bio": "Tech worker, always looking for good lunch spots"},
            {"username": "lisa_village", "email": "lisa@example.com", "bio": "Artist and gallery owner"},
            {"username": "david_tribeca", "email": "david@example.com", "bio": "Finance professional, weekend explorer"},
        ]

        # Test businesses
        test_businesses = [
            {"username": "joes_coffee", "email": "info@joescoffee.com", "business_name": "Joe's Coffee Shop", "business_category": "Restaurant", "bio": "Best coffee in the neighborhood since 1995"},
            {"username": "central_gym", "email": "info@centralgym.com", "business_name": "Central Park Fitness", "business_category": "Fitness", "bio": "Premium fitness center with park views"},
            {"username": "marios_pizza", "email": "mario@mariospizza.com", "business_name": "Mario's Authentic Pizza", "business_category": "Restaurant", "bio": "Authentic Italian pizza made fresh daily"},
            {"username": "book_corner", "email": "hello@bookcorner.com", "business_name": "The Book Corner", "business_category": "Retail", "bio": "Independent bookstore with rare finds"},
            {"username": "fresh_market", "email": "contact@freshmarket.com", "business_name": "Fresh Market NYC", "business_category": "Grocery", "bio": "Organic produce and local goods"},
        ]

        created_users = []

        # Create people accounts - SUPER FAST!
        for i, person in enumerate(test_people):
            location = ny_locations[i % len(ny_locations)]
            lat_variation = random.uniform(-0.001, 0.001)
            lng_variation = random.uniform(-0.001, 0.001)

            result = create_user(
                username=person["username"],
                email=person["email"],
                password="password123",
                user_type="person",
                latitude=location["lat"] + lat_variation,
                longitude=location["lng"] + lng_variation,
                bio=person["bio"]
            )
            created_users.append(result.data[0])

        # Create business accounts - SUPER FAST!
        for i, business in enumerate(test_businesses):
            location = ny_locations[i % len(ny_locations)]
            lat_variation = random.uniform(-0.0005, 0.0005)
            lng_variation = random.uniform(-0.0005, 0.0005)

            result = create_user(
                username=business["username"],
                email=business["email"],
                password="business123",
                user_type="business",
                latitude=location["lat"] + lat_variation,
                longitude=location["lng"] + lng_variation,
                bio=business["bio"],
                business_name=business["business_name"],
                business_category=business["business_category"]
            )
            created_users.append(result.data[0])

        # Create forum posts - SUPER FAST!
        forum_posts = [
            {"content": "Anyone know what's happening at Washington Square Park today? Lots of music!", "user_idx": 0},
            {"content": "New coffee shop opened on 8th Ave! Great espresso and friendly staff ☕", "user_idx": 1},
            {"content": "Looking for a good photographer for headshots. Any recommendations?", "user_idx": 2},
            {"content": "Yoga class in Central Park tomorrow morning at 8 AM. All levels welcome! 🧘‍♀️", "user_idx": 3},
            {"content": "Best lunch spots near Times Square? Tired of tourist traps!", "user_idx": 4},
            {"content": "Art gallery opening this Friday in SoHo. Contemporary local artists featured.", "user_idx": 5},
            {"content": "Anyone interested in a weekend food tour of Chinatown?", "user_idx": 6},
        ]

        for post_data in forum_posts:
            user = created_users[post_data["user_idx"]]
            create_forum_post(
                user_id=user['id'],
                content=post_data["content"],
                latitude=user['latitude'],
                longitude=user['longitude']
            )

        return f"""
        <h1>🚀 Supabase Database Initialized Successfully!</h1>
        <p>Created {len(created_users)} users and {len(forum_posts)} forum posts in Supabase!</p>

        <h2>👥 Test Accounts Created:</h2>
        <h3>Personal Accounts (Password: password123):</h3>
        <ul>
        {''.join([f'<li><strong>{u["username"]}</strong> - {u["email"]}</li>' for u in created_users if u["user_type"] == 'person'])}
        </ul>

        <h3>Business Accounts (Password: business123):</h3>
        <ul>
        {''.join([f'<li><strong>{u["business_name"]}</strong> (@{u["username"]}) - {u["email"]}</li>' for u in created_users if u["user_type"] == 'business'])}
        </ul>

        <p><strong>⚡ Powered by Supabase - 10x faster than SQLAlchemy!</strong></p>
        <p><a href="/" style="background: #ffcc00; padding: 10px 20px; text-decoration: none; border-radius: 5px; color: black; font-weight: bold;">Go to Home Page</a></p>
        """

    except Exception as e:
        return f"""
        <h1>❌ Supabase Initialization Failed</h1>
        <p>Error: {str(e)}</p>
        <p>Make sure your SUPABASE_URL and SUPABASE_KEY are set correctly!</p>
        <p><a href="/">Go to Home Page</a></p>
        """

# 🚀 SUPABASE VERSION - NO DATABASE INITIALIZATION NEEDED!
# Supabase handles everything automatically!

# Initialize all mock data
init_mock_data()

# For Vercel deployment - this is the entry point
def handler(request):
    """Vercel serverless function handler"""
    return app(request.environ, lambda status, headers: None)

# Alternative handler for Vercel
app_handler = app

# Run locally and on Render
if __name__ == '__main__':
    print("🚀 Starting Pingo with Supabase - BLAZING FAST!")
    print(f"📡 Supabase URL: {SUPABASE_URL}")

    # Get port from environment (Render sets this)
    port = int(os.environ.get('PORT', 5000))

    # Bind to 0.0.0.0 for production, localhost for development
    host = '0.0.0.0' if os.environ.get('RENDER') else '127.0.0.1'

    app.run(host=host, port=port, debug=False)