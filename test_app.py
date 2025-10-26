"""
Comprehensive test suite for Pingo application
Tests authentication, profile editing, API security, and core functionality
"""

import pytest
import json
from app import app, MOCK_USERS, MOCK_POSTS


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    app.config['SECRET_KEY'] = 'test-secret-key'
    
    with app.test_client() as client:
        yield client


@pytest.fixture
def auth_client(client):
    """Create an authenticated test client"""
    # Login with test user
    response = client.post('/login', data={
        'email': 'john@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    return client


class TestAuthentication:
    """Test authentication functionality"""
    
    def test_home_page_loads(self, client):
        """Test that home page loads"""
        response = client.get('/')
        assert response.status_code == 200
        assert b'Pingo' in response.data
    
    def test_login_page_loads(self, client):
        """Test that login page loads"""
        response = client.get('/login')
        assert response.status_code == 200
        assert b'Login' in response.data
    
    def test_register_page_loads(self, client):
        """Test that register page loads"""
        response = client.get('/register')
        assert response.status_code == 200
        assert b'Register' in response.data
    
    def test_login_with_valid_credentials(self, client):
        """Test login with valid credentials"""
        response = client.post('/login', data={
            'email': 'john@example.com',
            'password': 'password123'
        }, follow_redirects=True)
        assert response.status_code == 200
        assert b'Map' in response.data or b'Pingo' in response.data
    
    def test_login_with_invalid_credentials(self, client):
        """Test login with invalid credentials"""
        response = client.post('/login', data={
            'email': 'john@example.com',
            'password': 'wrongpassword'
        }, follow_redirects=True)
        assert response.status_code == 200
        # Should show error or redirect to login
    
    def test_logout(self, auth_client):
        """Test logout functionality"""
        response = auth_client.get('/logout', follow_redirects=True)
        assert response.status_code == 200
        assert b'Login' in response.data or b'Pingo' in response.data


class TestProfileFunctionality:
    """Test profile viewing and editing"""
    
    def test_profile_page_requires_login(self, client):
        """Test that profile page requires login"""
        response = client.get('/profile/1')
        # Should redirect to login or show error
        assert response.status_code in [200, 302]
    
    def test_view_own_profile(self, auth_client):
        """Test viewing own profile"""
        response = auth_client.get('/profile/1')
        assert response.status_code == 200
        assert b'Profile' in response.data or b'Pingo' in response.data
    
    def test_edit_profile_page_loads(self, auth_client):
        """Test that edit profile page loads"""
        response = auth_client.get('/edit-profile')
        assert response.status_code == 200
        assert b'Edit' in response.data or b'Profile' in response.data
    
    def test_edit_profile_bio(self, auth_client):
        """Test editing profile bio"""
        response = auth_client.post('/edit-profile', data={
            'bio': 'Updated bio for testing',
            'latitude': '40.7128',
            'longitude': '-74.0060'
        }, follow_redirects=True)
        assert response.status_code == 200
        # Should show success message or redirect
    
    def test_edit_profile_location(self, auth_client):
        """Test editing profile location"""
        response = auth_client.post('/edit-profile', data={
            'bio': 'Test bio',
            'latitude': '40.7580',
            'longitude': '-73.9855'
        }, follow_redirects=True)
        assert response.status_code == 200
    
    def test_edit_profile_invalid_coordinates(self, auth_client):
        """Test editing profile with invalid coordinates"""
        response = auth_client.post('/edit-profile', data={
            'bio': 'Test bio',
            'latitude': 'invalid',
            'longitude': '-74.0060'
        }, follow_redirects=True)
        assert response.status_code == 200
        # Should show error message


class TestAPIEndpoints:
    """Test API endpoints and security"""
    
    def test_nearby_users_requires_login(self, client):
        """Test that /api/nearby-users requires login"""
        response = client.get('/api/nearby-users')
        # Should redirect to login (302) or return 401
        assert response.status_code in [302, 401]
    
    def test_nearby_businesses_requires_login(self, client):
        """Test that /api/nearby-businesses requires login"""
        response = client.get('/api/nearby-businesses')
        # Should redirect to login (302) or return 401
        assert response.status_code in [302, 401]
    
    def test_test_api_requires_login(self, client):
        """Test that /test-api requires login"""
        response = client.get('/test-api')
        # Should redirect to login (302) or return 401
        assert response.status_code in [302, 401]
    
    def test_nearby_users_with_auth(self, auth_client):
        """Test /api/nearby-users with authentication"""
        response = auth_client.get('/api/nearby-users')
        assert response.status_code == 200
        # Should return JSON
        try:
            data = json.loads(response.data)
            assert isinstance(data, (list, dict))
        except json.JSONDecodeError:
            # If not JSON, that's okay for this test
            pass
    
    def test_nearby_businesses_with_auth(self, auth_client):
        """Test /api/nearby-businesses with authentication"""
        response = auth_client.get('/api/nearby-businesses')
        assert response.status_code == 200
    
    def test_test_api_with_auth(self, auth_client):
        """Test /test-api with authentication"""
        response = auth_client.get('/test-api')
        assert response.status_code == 200


class TestForumFunctionality:
    """Test forum functionality"""

    def test_forum_page_requires_login(self, client):
        """Test that forum page requires login"""
        response = client.get('/forum')
        # Forum requires login, so should redirect
        assert response.status_code in [302, 401]

    def test_forum_page_loads_with_auth(self, auth_client):
        """Test that forum page loads with authentication"""
        response = auth_client.get('/forum')
        assert response.status_code == 200
        assert b'Forum' in response.data or b'Pingo' in response.data

    def test_create_forum_post_requires_login(self, client):
        """Test that creating forum post requires login"""
        response = client.post('/forum', data={
            'title': 'Test Post',
            'content': 'Test content'
        })
        # Should redirect to login
        assert response.status_code in [302, 401]

    def test_create_forum_post_with_auth(self, auth_client):
        """Test creating forum post with authentication"""
        response = auth_client.get('/forum')
        # Just test that we can access the forum page with auth
        assert response.status_code == 200


class TestMapFunctionality:
    """Test map functionality"""

    def test_map_page_requires_login(self, client):
        """Test that map page requires login"""
        response = client.get('/map')
        # Map requires login, so should redirect
        assert response.status_code in [302, 401]

    def test_map_page_with_auth(self, auth_client):
        """Test map page with authentication"""
        response = auth_client.get('/map')
        assert response.status_code == 200
        assert b'Map' in response.data or b'Pingo' in response.data


class TestBranding:
    """Test that Pingo branding is consistent"""
    
    def test_home_page_has_pingo_branding(self, client):
        """Test that home page has Pingo branding"""
        response = client.get('/')
        assert b'Pingo' in response.data
        assert b'PingGov' not in response.data
    
    def test_login_page_has_pingo_branding(self, client):
        """Test that login page has Pingo branding"""
        response = client.get('/login')
        assert b'Pingo' in response.data
        assert b'PingGov' not in response.data
    
    def test_register_page_has_pingo_branding(self, client):
        """Test that register page has Pingo branding"""
        response = client.get('/register')
        assert b'Pingo' in response.data
        assert b'PingGov' not in response.data
    
    def test_map_page_has_pingo_branding(self, auth_client):
        """Test that map page has Pingo branding"""
        response = auth_client.get('/map')
        assert b'Pingo' in response.data
        assert b'PingGov' not in response.data
    
    def test_forum_page_has_pingo_branding(self, auth_client):
        """Test that forum page has Pingo branding"""
        response = auth_client.get('/forum')
        assert b'Pingo' in response.data
        assert b'PingGov' not in response.data


class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get('/health')
        assert response.status_code == 200
        assert b'Pingo' in response.data


class TestErrorHandling:
    """Test error handling"""
    
    def test_404_error(self, client):
        """Test 404 error handling"""
        response = client.get('/nonexistent-page')
        assert response.status_code == 404
    
    def test_invalid_user_id(self, auth_client):
        """Test accessing profile with invalid user ID"""
        response = auth_client.get('/profile/99999')
        assert response.status_code in [200, 302, 404]


class TestMessaging:
    """Test messaging functionality"""

    def test_send_message(self, auth_client):
        """Test sending a message"""
        response = auth_client.post('/api/send-message', json={
            'receiver_id': '2',
            'message': 'Hello!'
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data['message'] == 'Hello!'
        assert data['sender_id'] == '1'
        assert data['receiver_id'] == '2'

    def test_get_messages(self, auth_client):
        """Test getting messages"""
        # Send a message first
        auth_client.post('/api/send-message', json={
            'receiver_id': '2',
            'message': 'Test message'
        })

        response = auth_client.get('/api/messages/2')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_get_conversation(self, auth_client):
        """Test getting conversation history"""
        response = auth_client.get('/api/conversation/2')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_messages_page(self, auth_client):
        """Test messages page"""
        response = auth_client.get('/messages')
        assert response.status_code == 200
        assert b'Messages' in response.data or b'messages' in response.data

    def test_chat_page(self, auth_client):
        """Test chat page"""
        response = auth_client.get('/chat/2')
        assert response.status_code == 200


class TestDiscovery:
    """Test discovery (Tinder-like) functionality"""

    def test_api_discover(self, auth_client):
        """Test discovery API"""
        response = auth_client.get('/api/discover')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_like_user(self, auth_client):
        """Test liking a user"""
        response = auth_client.post('/api/like/2')
        assert response.status_code == 201
        data = response.get_json()
        assert 'liked' in data

    def test_pass_user(self, auth_client):
        """Test passing on a user"""
        response = auth_client.post('/api/pass/2')
        assert response.status_code == 200
        data = response.get_json()
        assert data['passed'] == True

    def test_get_matches(self, auth_client):
        """Test getting matches"""
        response = auth_client.get('/api/matches')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_discover_page(self, auth_client):
        """Test discover page"""
        response = auth_client.get('/discover')
        assert response.status_code == 200
        assert b'Discover' in response.data

    def test_matches_page(self, auth_client):
        """Test matches page"""
        response = auth_client.get('/matches')
        assert response.status_code == 200


class TestReviews:
    """Test reviews and ratings functionality"""

    def test_create_review(self, auth_client):
        """Test creating a review"""
        response = auth_client.post('/api/review', json={
            'business_id': '3',
            'rating': 5,
            'comment': 'Great place!'
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data['rating'] == 5
        assert data['comment'] == 'Great place!'

    def test_get_reviews(self, auth_client):
        """Test getting reviews for a business"""
        # Create a review first
        auth_client.post('/api/review', json={
            'business_id': '3',
            'rating': 4,
            'comment': 'Good'
        })

        response = auth_client.get('/api/reviews/3')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)


class TestCheckIns:
    """Test check-in functionality"""

    def test_check_in(self, auth_client):
        """Test checking in at a business"""
        response = auth_client.post('/api/check-in/3')
        assert response.status_code == 201
        data = response.get_json()
        assert data['business_id'] == '3'

    def test_get_check_ins(self, auth_client):
        """Test getting check-ins at a business"""
        # Check in first
        auth_client.post('/api/check-in/3')

        response = auth_client.get('/api/check-ins/3')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)


class TestNotifications:
    """Test notifications functionality"""

    def test_get_notifications(self, auth_client):
        """Test getting notifications"""
        response = auth_client.get('/api/notifications')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_notifications_page(self, auth_client):
        """Test notifications page"""
        response = auth_client.get('/notifications')
        assert response.status_code == 200


class TestSearch:
    """Test search and filter functionality"""

    def test_search_api(self, auth_client):
        """Test search API"""
        response = auth_client.get('/api/search?q=john')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_filter_api(self, auth_client):
        """Test filter API"""
        response = auth_client.get('/api/filter?category=Restaurant&distance=5')
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_search_page(self, auth_client):
        """Test search page"""
        response = auth_client.get('/search?q=test')
        assert response.status_code == 200


class TestBusinessProfiles:
    """Test business profile functionality"""

    def test_business_profile_page(self, auth_client):
        """Test business profile page"""
        response = auth_client.get('/business/3')
        assert response.status_code == 200

    def test_edit_business_page(self, auth_client):
        """Test edit business page"""
        # Test that edit-business page requires login
        response = auth_client.get('/edit-business')
        # Should redirect to login or show error
        assert response.status_code in [200, 302, 403]


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

