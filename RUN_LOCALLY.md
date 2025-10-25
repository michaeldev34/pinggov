# 🚀 How to Run Pingo Locally

**Quick Start**: 3 simple steps to get Pingo running on your machine!

---

## ⚡ Quick Start (2 minutes)

### Step 1: Navigate to Project Directory
```bash
cd /Users/miguelcamacho/Documents/augment-projects/pinggov_v25oct2025
```

### Step 2: Install Dependencies (First Time Only)
```bash
python3 -m pip install -r requirements.txt
```

### Step 3: Run the App
```bash
python3 app.py
```

### Step 4: Open in Browser
```
http://127.0.0.1:5000
```

**That's it!** 🎉

---

## 📋 Detailed Setup Instructions

### Prerequisites
- Python 3.9+ installed
- Terminal/Command Prompt access
- Web browser

### Verify Python Installation
```bash
python3 --version
# Should output: Python 3.9.6 (or higher)
```

### Step-by-Step Setup

#### 1. Navigate to Project Directory
```bash
cd /Users/miguelcamacho/Documents/augment-projects/pinggov_v25oct2025
```

#### 2. Create Virtual Environment (Optional but Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
# On Windows: venv\Scripts\activate
```

#### 3. Install Dependencies
```bash
# Install all required packages
python3 -m pip install -r requirements.txt

# Verify installation
python3 -m pip list
```

#### 4. Run the Application
```bash
python3 app.py
```

#### 5. Expected Output
```
⚠️  Supabase connection failed: Supabase credentials not configured
📝 Using mock data for development
🚀 Starting Pingo with Supabase - BLAZING FAST!
📡 Supabase URL: https://your-project.supabase.co
 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

---

## 🌐 Accessing the App

### In Your Browser
```
http://127.0.0.1:5000
```

### What You'll See
- Pingo home page with yellow/black/white theme
- Navigation menu with links to:
  - Map
  - Forum
  - Login/Register

---

## 👤 Test Login Credentials

### Personal Account
```
Email: john@example.com
Password: password123
```

### Business Account
```
Email: info@joescoffee.com
Password: business123
```

### All Test Users
See `TEST_USERS.md` for complete list of 12 test accounts

---

## 🧪 Testing the App

### Test Profile Editing
1. Login with `john@example.com` / `password123`
2. Click on your profile (top right)
3. Click "✏️ Edit Profile" button
4. Update your bio or location
5. Click "💾 Save Changes"
6. Verify changes appear on profile

### Test API Security
1. Open new browser tab (incognito)
2. Try to access: `http://127.0.0.1:5000/api/nearby-users`
3. Should redirect to login page
4. Login first, then try again
5. Should return JSON data

### Test Forum
1. Login
2. Go to Forum page
3. View existing posts
4. Create a new post

### Test Map
1. Login
2. Go to Map page
3. Click "Show Nearby Users"
4. Click "Show Nearby Businesses"
5. Click on markers to see profiles

---

## 🧪 Running Tests

### Run All Tests
```bash
python3 -m pytest test_app.py -v
```

### Run Tests with Coverage
```bash
python3 -m pytest test_app.py -v --cov=app --cov-report=term-missing
```

### Run Specific Test Category
```bash
# Authentication tests
python3 -m pytest test_app.py::TestAuthentication -v

# Profile tests
python3 -m pytest test_app.py::TestProfileFunctionality -v

# API tests
python3 -m pytest test_app.py::TestAPIEndpoints -v
```

### Expected Output
```
============================= test session starts ==============================
collected 32 items

test_app.py::TestAuthentication::test_home_page_loads PASSED             [  3%]
test_app.py::TestAuthentication::test_login_page_loads PASSED            [  6%]
...
======================== 32 passed in 0.36s =========================
```

---

## 🛑 Stopping the App

### Stop the Server
```bash
# Press CTRL+C in the terminal where the app is running
Press CTRL+C to quit
```

### Deactivate Virtual Environment (If Used)
```bash
deactivate
```

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution**: Install dependencies
```bash
python3 -m pip install -r requirements.txt
```

### Issue: "Address already in use"
**Solution**: App is already running on port 5000
```bash
# Option 1: Stop the other instance (CTRL+C)
# Option 2: Run on different port
python3 -c "import os; os.environ['PORT']='5001'; exec(open('app.py').read())"
```

### Issue: "Connection refused" when accessing http://127.0.0.1:5000
**Solution**: Make sure app is running
```bash
# Check if app is running
ps aux | grep app.py

# If not running, start it
python3 app.py
```

### Issue: Tests failing
**Solution**: Make sure dependencies are installed
```bash
python3 -m pip install -r requirements.txt
python3 -m pytest test_app.py -v
```

### Issue: "Permission denied" on macOS
**Solution**: Make file executable
```bash
chmod +x app.py
python3 app.py
```

---

## 📁 Project Structure

```
pingo/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── test_app.py              # Test suite (32 tests)
├── templates/               # HTML templates
│   ├── index.html           # Home page
│   ├── login.html           # Login page
│   ├── register.html        # Register page
│   ├── profile.html         # Profile page
│   ├── edit_profile.html    # Edit profile page
│   ├── map.html             # Map page
│   └── forum.html           # Forum page
├── TEST_USERS.md            # Test credentials
├── QUICK_START_GUIDE.md     # Quick start guide
└── RUN_LOCALLY.md           # This file
```

---

## 🌍 Environment Variables (Optional)

### For Supabase Connection
Create a `.env` file in the project root:
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
SECRET_KEY=your-secret-key
```

### Without .env File
App runs with mock data automatically (perfect for development)

---

## 📊 Features Available Locally

### ✅ Working Features
- User authentication (login/register)
- Profile viewing and editing
- Forum posts viewing
- Map with nearby users/businesses
- API endpoints (with login required)
- Health check endpoint
- Mock data for testing

### ⚠️ Limited Features (Without Supabase)
- Data persistence (resets on app restart)
- Real database operations
- Production-level performance

---

## 🎯 Common Tasks

### View App Logs
```bash
# Logs appear in the terminal where app is running
# Look for messages like:
# - "GET /login"
# - "POST /login"
# - "GET /profile/1"
```

### Clear Browser Cache
```bash
# Chrome: Ctrl+Shift+Delete (or Cmd+Shift+Delete on Mac)
# Firefox: Ctrl+Shift+Delete
# Safari: Develop > Empty Web Caches
```

### Test with Different User
1. Logout (click Logout button)
2. Login with different credentials
3. Test features with that user

### Check App Status
```bash
curl http://127.0.0.1:5000/health
# Should return: {"status": "ok", "message": "Pingo is running!"}
```

---

## 📱 Mobile Testing

### Access from Mobile Device
1. Find your computer's IP address:
   ```bash
   ifconfig | grep "inet "
   # Look for something like: 192.168.1.100
   ```

2. On mobile device, visit:
   ```
   http://192.168.1.100:5000
   ```

3. Test responsive design

---

## 🚀 Next Steps

### After Running Locally
1. ✅ Test all features with test users
2. ✅ Run the test suite
3. ✅ Try profile editing
4. ✅ Check API security
5. ✅ Review code in app.py

### Ready for Deployment
- Deploy to staging environment
- Run performance tests
- Security audit
- User acceptance testing
- Deploy to production

---

## 📞 Quick Reference

| Task | Command |
|------|---------|
| Start app | `python3 app.py` |
| Run tests | `python3 -m pytest test_app.py -v` |
| Install deps | `python3 -m pip install -r requirements.txt` |
| Check health | `curl http://127.0.0.1:5000/health` |
| Stop app | `CTRL+C` |
| View logs | Check terminal output |

---

## ✅ Verification Checklist

After starting the app, verify:
- [ ] App starts without errors
- [ ] Can access http://127.0.0.1:5000
- [ ] Home page loads with Pingo branding
- [ ] Can login with test credentials
- [ ] Can view profile
- [ ] Can edit profile
- [ ] Can access forum
- [ ] Can access map
- [ ] Health check returns OK
- [ ] All 32 tests pass

---

## 🎉 You're Ready!

Everything is set up and ready to go. Just run:

```bash
python3 app.py
```

Then open: **http://127.0.0.1:5000**

**Happy testing!** 🚀

---

**Last Updated**: 2025-10-25  
**Status**: ✅ Ready to Run  
**Questions?**: Check QUICK_START_GUIDE.md or TEST_USERS.md

