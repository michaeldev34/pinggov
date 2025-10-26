# 📋 Pingo Feature Breakdown - What's Needed

## 1️⃣ MESSAGING SYSTEM

### Current State: ❌ NOT IMPLEMENTED

### What's Needed:

**Backend**:
```python
# New endpoints needed:
POST /api/send-message
  - sender_id, receiver_id, message
  - Returns: message object with timestamp

GET /api/messages/<user_id>
  - Returns: all messages for user (sent + received)
  - Sorted by timestamp (newest first)

GET /api/conversation/<other_user_id>
  - Returns: conversation history with specific user
  - Pagination support

DELETE /api/message/<message_id>
  - Delete a message

PUT /api/message/<message_id>/read
  - Mark message as read
```

**Database**:
```
messages table:
- id (UUID)
- sender_id (UUID)
- receiver_id (UUID)
- message (TEXT)
- read (BOOLEAN)
- created_at (TIMESTAMP)
```

**Frontend**:
- `messages.html` page
- Message list view
- Conversation view
- Message input form
- Real-time message display (optional: WebSocket)

**Effort**: 6-8 hours

---

## 2️⃣ USER DISCOVERY (Tinder-like)

### Current State: ❌ NOT IMPLEMENTED

### What's Needed:

**Backend**:
```python
# New endpoints:
GET /api/discover
  - Returns: nearby users (not yet liked/passed)
  - Excludes: current user, already connected
  - Limit: 10 users per request
  - Sorted by: distance, then rating

POST /api/like/<user_id>
  - Like a user
  - Check for mutual match

POST /api/pass/<user_id>
  - Pass on a user

GET /api/matches
  - Returns: mutual matches (both liked each other)
```

**Database**:
```
likes table:
- id (UUID)
- user_id (UUID)
- liked_user_id (UUID)
- created_at (TIMESTAMP)
- UNIQUE(user_id, liked_user_id)
```

**Frontend**:
- `discover.html` page
- Card stack component
- Swipe/like/pass buttons
- Profile preview (name, bio, photo, distance)
- Match notification

**Effort**: 8-10 hours

---

## 3️⃣ BUSINESS PROFILES

### Current State: ⚠️ PARTIAL (basic info only)

### What's Needed:

**Enhancements**:
- Business photos/gallery
- Hours of operation (Mon-Sun, open-close times)
- Services/menu items
- Contact info (phone, website, email)
- Verification badge
- Business description
- Amenities (WiFi, parking, etc)

**Backend**:
```python
# New endpoints:
PUT /api/business/profile
  - Update business info
  - Upload photos

GET /api/business/<business_id>
  - Get full business profile

POST /api/business/verify
  - Request verification
  - Admin approval needed
```

**Database**:
```
Add to users table:
- business_photos (JSON array of URLs)
- business_hours (JSON object)
- business_phone (TEXT)
- business_website (TEXT)
- business_verified (BOOLEAN)
- business_description (TEXT)
- business_amenities (JSON array)
```

**Frontend**:
- `business_profile.html` page
- Photo gallery
- Hours display
- Contact buttons
- Review section
- Check-in button

**Effort**: 6-8 hours

---

## 4️⃣ REVIEWS & RATINGS

### Current State: ❌ NOT IMPLEMENTED

### What's Needed:

**Backend**:
```python
# New endpoints:
POST /api/review
  - Create review for business
  - rating (1-5), comment

GET /api/reviews/<business_id>
  - Get all reviews for business
  - Sorted by: newest first

DELETE /api/review/<review_id>
  - Delete own review

PUT /api/review/<review_id>
  - Edit own review
```

**Database**:
```
reviews table:
- id (UUID)
- reviewer_id (UUID)
- business_id (UUID)
- rating (INT 1-5)
- comment (TEXT)
- created_at (TIMESTAMP)
```

**Frontend**:
- Review form (rating + comment)
- Review list
- Star rating display
- Average rating calculation
- Review count

**Effort**: 4-5 hours

---

## 5️⃣ CHECK-IN FEATURE

### Current State: ❌ NOT IMPLEMENTED

### What's Needed:

**Backend**:
```python
# New endpoints:
POST /api/check-in/<business_id>
  - Check in at business
  - Returns: check-in confirmation

GET /api/check-ins/<business_id>
  - Get recent check-ins at business
  - For business owner analytics

GET /api/my-check-ins
  - Get user's check-in history
```

**Database**:
```
check_ins table:
- id (UUID)
- user_id (UUID)
- business_id (UUID)
- created_at (TIMESTAMP)
```

**Frontend**:
- Check-in button on business profile
- Check-in confirmation
- Check-in history page
- Business check-in analytics

**Effort**: 3-4 hours

---

## 6️⃣ FORUM IMPROVEMENTS

### Current State: ⚠️ PARTIAL (shows all posts)

### What's Needed:

**Backend**:
```python
# Modify existing endpoint:
GET /api/forum
  - Filter by distance (5km default)
  - Only show nearby posts
  - Pagination support

# New endpoints:
POST /api/forum/<post_id>/comment
  - Add comment to post

POST /api/forum/<post_id>/like
  - Like a post

DELETE /api/forum/<post_id>
  - Delete own post

PUT /api/forum/<post_id>
  - Edit own post
```

**Database**:
```
Add to forum_posts:
- likes_count (INT)
- comments_count (INT)

New table - comments:
- id (UUID)
- post_id (UUID)
- user_id (UUID)
- comment (TEXT)
- created_at (TIMESTAMP)
```

**Frontend**:
- Filter posts by distance
- Comments section
- Like button
- Delete/edit buttons (own posts)
- Real-time updates

**Effort**: 4-5 hours

---

## 7️⃣ NOTIFICATIONS

### Current State: ❌ NOT IMPLEMENTED

### What's Needed:

**Backend**:
```python
# New endpoints:
GET /api/notifications
  - Get user's notifications
  - Unread count

PUT /api/notification/<notification_id>/read
  - Mark as read

DELETE /api/notification/<notification_id>
  - Delete notification
```

**Database**:
```
notifications table:
- id (UUID)
- user_id (UUID)
- type (message, connection, review, etc)
- related_user_id (UUID)
- message (TEXT)
- read (BOOLEAN)
- created_at (TIMESTAMP)
```

**Frontend**:
- Notification bell icon
- Notification dropdown
- Notification page
- Mark as read
- Delete notification

**Effort**: 4-5 hours

---

## 8️⃣ SEARCH & FILTERS

### Current State: ❌ NOT IMPLEMENTED

### What's Needed:

**Backend**:
```python
# New endpoints:
GET /api/search?q=<query>
  - Search users and businesses
  - By name, category, etc

GET /api/filter?category=<cat>&rating=<rating>&distance=<km>
  - Filter businesses
  - By category, rating, distance
```

**Frontend**:
- Search bar
- Filter options
- Results page
- Sort options (distance, rating, etc)

**Effort**: 3-4 hours

---

## TOTAL EFFORT ESTIMATE

| Feature | Hours | Priority |
|---------|-------|----------|
| Messaging | 6-8 | 🔴 Critical |
| Discovery Cards | 8-10 | 🔴 Critical |
| Business Profiles | 6-8 | 🟠 High |
| Reviews & Ratings | 4-5 | 🟠 High |
| Check-ins | 3-4 | 🟡 Medium |
| Forum Improvements | 4-5 | 🟡 Medium |
| Notifications | 4-5 | 🟡 Medium |
| Search & Filters | 3-4 | 🟡 Medium |
| **TOTAL** | **38-49** | |

**Timeline**: 1-2 weeks for MVP

