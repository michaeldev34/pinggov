# 🗺️ Pingo Implementation Roadmap

## 🎯 MVP Requirements (Minimum Viable Product)

To launch Pingo as a "Facebook + Tinder + Rappi" hybrid, you need:

---

## PHASE 1: MESSAGING & CONNECTIONS (Critical)

### 1.1 Direct Messaging System
**Why**: Core feature for user engagement
**What to build**:
- Messages table (sender_id, receiver_id, message, timestamp)
- `/api/messages` endpoint
- `/api/send-message` endpoint
- `messages.html` page
- Real-time message display

**Effort**: 4-6 hours

### 1.2 Connection Requests
**Why**: Users need to connect before messaging
**What to build**:
- Connections table (user_id, connected_user_id, status)
- Add/accept/reject connection endpoints
- Connection list page
- Mutual connections display

**Effort**: 3-4 hours

---

## PHASE 2: USER DISCOVERY (Tinder-like)

### 2.1 Discovery Cards
**Why**: Core Tinder feature - swipe through nearby people
**What to build**:
- Discovery page with card stack
- Like/pass buttons
- Mutual match detection
- Quick profile preview
- `/api/discover` endpoint

**Effort**: 6-8 hours

### 2.2 User Profiles Enhancement
**Why**: Need more info for discovery
**What to build**:
- Profile photos (upload to Supabase storage)
- Interests/tags
- Age/gender (optional)
- Verification badges
- Rating system

**Effort**: 5-6 hours

---

## PHASE 3: BUSINESS FEATURES

### 3.1 Business Profile Completion
**Why**: Businesses need to be discoverable
**What to build**:
- Business photos/gallery
- Hours of operation
- Services/menu
- Contact info
- Verification process
- Business dashboard

**Effort**: 6-8 hours

### 3.2 Business Reviews & Ratings
**Why**: Trust and credibility
**What to build**:
- Reviews table
- Rating system (1-5 stars)
- Review display on business profile
- User review history
- `/api/reviews` endpoints

**Effort**: 4-5 hours

### 3.3 Check-in Feature
**Why**: Engagement and analytics
**What to build**:
- Check-ins table
- Check-in button on business profile
- Check-in history
- Business analytics (visitor count)

**Effort**: 3-4 hours

---

## PHASE 4: FORUM IMPROVEMENTS

### 4.1 Location-Based Forum
**Why**: Currently shows ALL posts, should show only nearby
**What to build**:
- Filter posts by distance (5km default)
- Show only nearby posts
- Post deletion
- Post editing

**Effort**: 2-3 hours

### 4.2 Forum Engagement
**Why**: Increase interaction
**What to build**:
- Comments/replies on posts
- Likes/reactions
- Real-time updates
- Notification on replies

**Effort**: 4-5 hours

---

## PHASE 5: NOTIFICATIONS & SEARCH

### 5.1 Notification System
**Why**: Keep users engaged
**What to build**:
- Notifications table
- New message alerts
- Connection request alerts
- Forum reply alerts
- Business updates
- Notification page

**Effort**: 4-5 hours

### 5.2 Search & Filters
**Why**: Help users find what they want
**What to build**:
- Search by name
- Filter by category
- Filter by rating
- Filter by distance
- Search page

**Effort**: 3-4 hours

---

## 📋 Database Schema Additions

```sql
-- Connections
CREATE TABLE connections (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    connected_user_id UUID REFERENCES users(id),
    status TEXT (pending, accepted, blocked),
    created_at TIMESTAMP
);

-- Messages
CREATE TABLE messages (
    id UUID PRIMARY KEY,
    sender_id UUID REFERENCES users(id),
    receiver_id UUID REFERENCES users(id),
    message TEXT,
    read BOOLEAN DEFAULT false,
    created_at TIMESTAMP
);

-- Reviews
CREATE TABLE reviews (
    id UUID PRIMARY KEY,
    reviewer_id UUID REFERENCES users(id),
    business_id UUID REFERENCES users(id),
    rating INT (1-5),
    comment TEXT,
    created_at TIMESTAMP
);

-- Check-ins
CREATE TABLE check_ins (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    business_id UUID REFERENCES users(id),
    created_at TIMESTAMP
);

-- Notifications
CREATE TABLE notifications (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    type TEXT (message, connection, review, etc),
    related_user_id UUID,
    message TEXT,
    read BOOLEAN DEFAULT false,
    created_at TIMESTAMP
);

-- Favorites
CREATE TABLE favorites (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    business_id UUID REFERENCES users(id),
    created_at TIMESTAMP
);
```

---

## 🚀 Quick Start Implementation

### Recommended Order:
1. **Messaging** (enables connections)
2. **Discovery Cards** (core feature)
3. **Business Profiles** (business value)
4. **Forum Filtering** (quick win)
5. **Notifications** (engagement)

### Total Effort: 30-40 hours for MVP

---

## 💰 Business Model Opportunities

1. **Freemium for Users**: Free discovery, premium for advanced filters
2. **Business Subscriptions**: Featured listings, analytics, promotions
3. **Sponsored Businesses**: Pay to appear in discovery
4. **Premium Messaging**: Unlimited messages (free tier limited)
5. **Analytics**: Business insights dashboard

---

## 🎯 Success Metrics

- User retention (DAU/MAU)
- Messages sent per user
- Connections made
- Business check-ins
- Forum engagement
- App ratings

