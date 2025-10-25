# 🧪 Pingo Test Users Credentials

This document contains all test user credentials for testing the Pingo application.

## 📋 Quick Access

- **All Personal Accounts Password**: `password123`
- **All Business Accounts Password**: `business123`

---

## 👥 Personal User Accounts

### 1. John NYC
- **Email**: `john@example.com`
- **Password**: `password123`
- **Username**: `john_nyc`
- **Location**: Times Square, NYC (40.7589, -73.9851)
- **Bio**: "Love exploring NYC neighborhoods!"
- **User Type**: Person

### 2. Sarah Manhattan
- **Email**: `sarah@example.com`
- **Password**: `password123`
- **Username**: `sarah_manhattan`
- **Location**: Hell's Kitchen, NYC (40.7505, -73.9934)
- **Bio**: "Coffee enthusiast and local foodie"
- **User Type**: Person

### 3. Mike Downtown
- **Email**: `mike@example.com`
- **Password**: `password123`
- **Username**: `mike_downtown`
- **Location**: Central Park South, NYC (40.7614, -73.9776)
- **Bio**: "Photographer capturing city life"
- **User Type**: Person

### 4. Emma Uptown
- **Email**: `emma@example.com`
- **Password**: `password123`
- **Username**: `emma_uptown`
- **Location**: Upper West Side, NYC (40.7831, -73.9712)
- **Bio**: "Yoga instructor and wellness coach"
- **User Type**: Person

### 5. Alex Midtown
- **Email**: `alex@example.com`
- **Password**: `password123`
- **Username**: `alex_midtown`
- **Location**: Greenwich Village, NYC (40.7282, -73.9942)
- **Bio**: "Tech worker, always looking for good lunch spots"
- **User Type**: Person

### 6. Lisa Village
- **Email**: `lisa@example.com`
- **Password**: `password123`
- **Username**: `lisa_village`
- **Location**: Tribeca, NYC (40.7180, -74.0134)
- **Bio**: "Artist and gallery owner"
- **User Type**: Person

### 7. David Tribeca
- **Email**: `david@example.com`
- **Password**: `password123`
- **Username**: `david_tribeca`
- **Location**: Financial District, NYC (40.7061, -74.0087)
- **Bio**: "Finance professional, weekend explorer"
- **User Type**: Person

---

## 🏪 Business Accounts

### 1. Joe's Coffee Shop
- **Email**: `info@joescoffee.com`
- **Password**: `business123`
- **Username**: `joes_coffee`
- **Business Name**: "Joe's Coffee Shop"
- **Category**: Restaurant
- **Location**: Times Square area, NYC
- **Bio**: "Best coffee in the neighborhood since 1995"
- **User Type**: Business

### 2. Central Park Fitness
- **Email**: `info@centralgym.com`
- **Password**: `business123`
- **Username**: `central_gym`
- **Business Name**: "Central Park Fitness"
- **Category**: Fitness
- **Location**: Hell's Kitchen area, NYC
- **Bio**: "Premium fitness center with park views"
- **User Type**: Business

### 3. Mario's Authentic Pizza
- **Email**: `mario@mariospizza.com`
- **Password**: `business123`
- **Username**: `marios_pizza`
- **Business Name**: "Mario's Authentic Pizza"
- **Category**: Restaurant
- **Location**: Central Park South area, NYC
- **Bio**: "Authentic Italian pizza made fresh daily"
- **User Type**: Business

### 4. The Book Corner
- **Email**: `hello@bookcorner.com`
- **Password**: `business123`
- **Username**: `book_corner`
- **Business Name**: "The Book Corner"
- **Category**: Retail
- **Location**: Upper West Side area, NYC
- **Bio**: "Independent bookstore with rare finds"
- **User Type**: Business

### 5. Fresh Market NYC
- **Email**: `contact@freshmarket.com`
- **Password**: `business123`
- **Username**: `fresh_market`
- **Business Name**: "Fresh Market NYC"
- **Category**: Grocery
- **Location**: Greenwich Village area, NYC
- **Bio**: "Organic produce and local goods"
- **User Type**: Business

---

## 🧪 Testing Scenarios

### Scenario 1: Personal User Experience
1. Login as `john@example.com` / `password123`
2. View the map and see nearby users
3. Click "Show Nearby Businesses" to see local businesses
4. Visit the forum and create a post
5. Edit your profile and update your bio

### Scenario 2: Business User Experience
1. Login as `info@joescoffee.com` / `business123`
2. View your business profile
3. Edit profile to update business description
4. Post in the forum to promote your business
5. Check the map to see nearby customers

### Scenario 3: Social Interaction
1. Login as `sarah@example.com` / `password123`
2. View nearby users on the map
3. Click on a user marker to see their profile
4. Visit the forum to see community posts
5. Create a post asking for recommendations

### Scenario 4: Business Discovery
1. Login as `mike@example.com` / `password123`
2. Go to the map
3. Click "Show Nearby Businesses"
4. Click on business markers to see details
5. Visit business profiles to see ratings and info

---

## 🔐 Security Notes

- These are **TEST CREDENTIALS ONLY** - never use in production
- All passwords are intentionally simple for testing
- In production, enforce strong password requirements
- Consider implementing password reset functionality
- Add email verification for new accounts

---

## 🚀 Quick Login Links (Local Development)

When running locally at `http://127.0.0.1:5000`:

- [Login Page](http://127.0.0.1:5000/login)
- [Register Page](http://127.0.0.1:5000/register)
- [Map View](http://127.0.0.1:5000/map) (requires login)
- [Forum](http://127.0.0.1:5000/forum) (requires login)

---

## 📊 Test Data Summary

- **Total Personal Accounts**: 7
- **Total Business Accounts**: 5
- **Total Test Users**: 12
- **All Located In**: New York City area
- **Forum Posts**: Multiple test posts created by various users

---

## 🔄 Resetting Test Data

To reset test data in production (Supabase):
1. Visit: `https://your-app.vercel.app/init-database`
2. This will create all test users and sample forum posts
3. Note: Only works if database is empty

For local development:
- Test data is automatically available via mock data
- No database setup required

---

## 💡 Tips for Testing

1. **Test Different User Types**: Try both personal and business accounts
2. **Test Location Features**: Users in the same area should see each other
3. **Test Profile Editing**: Update bios, business info, and locations
4. **Test Forum**: Create posts and view posts from different users
5. **Test Map Interactions**: Click markers, view popups, navigate the map
6. **Test Authentication**: Try logging out and back in
7. **Test Security**: Try accessing protected pages without login

---

Last Updated: 2025-10-25

