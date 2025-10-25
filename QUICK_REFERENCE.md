# ⚡ Pingo - Quick Reference Card

**Everything you need to know to run Pingo locally!**

---

## 🚀 Start Pingo in 3 Commands

```bash
# 1. Navigate to project
cd /Users/miguelcamacho/Documents/augment-projects/pinggov_v25oct2025

# 2. Install dependencies (first time only)
python3 -m pip install -r requirements.txt

# 3. Run the app
python3 app.py
```

**Then open**: http://127.0.0.1:5000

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

**See TEST_USERS.md for 10 more accounts**

---

## 🧪 Run Tests

```bash
# All tests (32 tests, 0.36 seconds)
python3 -m pytest test_app.py -v

# With coverage report
python3 -m pytest test_app.py -v --cov=app --cov-report=term-missing

# Specific category
python3 -m pytest test_app.py::TestAuthentication -v
```

**Expected**: 32/32 tests passing ✅

---

## 🌐 Key URLs

| Page | URL |
|------|-----|
| Home | http://127.0.0.1:5000/ |
| Login | http://127.0.0.1:5000/login |
| Register | http://127.0.0.1:5000/register |
| Profile | http://127.0.0.1:5000/profile/1 |
| Edit Profile | http://127.0.0.1:5000/edit-profile |
| Map | http://127.0.0.1:5000/map |
| Forum | http://127.0.0.1:5000/forum |
| Health | http://127.0.0.1:5000/health |

---

## ✨ Features to Test

### Profile Editing
1. Login
2. Click profile (top right)
3. Click "✏️ Edit Profile"
4. Update bio/location
5. Save changes

### API Security
1. Open incognito window
2. Try: http://127.0.0.1:5000/api/nearby-users
3. Should redirect to login
4. Login, try again
5. Should return JSON

### Forum
1. Login
2. Go to Forum
3. View posts
4. Create new post

### Map
1. Login
2. Go to Map
3. Click "Show Nearby Users"
4. Click markers to see profiles

---

## 🛑 Stop the App

```bash
# Press CTRL+C in the terminal
Press CTRL+C to quit
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError" | `python3 -m pip install -r requirements.txt` |
| "Address already in use" | App already running, press CTRL+C to stop |
| "Connection refused" | Make sure app is running with `python3 app.py` |
| Tests failing | Install deps: `python3 -m pip install -r requirements.txt` |

---

## 📊 Project Status

| Item | Status |
|------|--------|
| Tests | ✅ 32/32 Passing |
| Coverage | ✅ 57% |
| App Running | ✅ YES |
| Security | ✅ Verified |
| Branding | ✅ Consistent |
| Ready | ✅ YES |

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| app.py | Main application (650 lines) |
| test_app.py | Test suite (32 tests) |
| requirements.txt | Dependencies |
| TEST_USERS.md | Test credentials |
| RUN_LOCALLY.md | Detailed setup guide |
| QUICK_START_GUIDE.md | Feature guide |

---

## 🎯 Common Commands

```bash
# Start app
python3 app.py

# Run all tests
python3 -m pytest test_app.py -v

# Check health
curl http://127.0.0.1:5000/health

# Install dependencies
python3 -m pip install -r requirements.txt

# Stop app
CTRL+C
```

---

## 🌍 Environment

- **Python**: 3.9.6+
- **Framework**: Flask 2.3.3
- **Database**: Mock data (no Supabase needed)
- **Port**: 5000
- **URL**: http://127.0.0.1:5000

---

## ✅ Verification Checklist

After starting the app:
- [ ] App starts without errors
- [ ] Can access http://127.0.0.1:5000
- [ ] Home page loads
- [ ] Can login
- [ ] Can view profile
- [ ] Can edit profile
- [ ] Can access forum
- [ ] Can access map
- [ ] Health check works
- [ ] All tests pass

---

## 📞 Documentation

- **RUN_LOCALLY.md** - Detailed setup instructions
- **QUICK_START_GUIDE.md** - Feature testing guide
- **TEST_USERS.md** - All test credentials
- **TEST_RESULTS.md** - Test results and coverage
- **TESTING_COMPLETE.md** - Testing summary
- **IMPLEMENTATION_SUMMARY.md** - What was built

---

## 🎉 You're Ready!

```bash
python3 app.py
```

Open: **http://127.0.0.1:5000**

**Happy testing!** 🚀

---

**Last Updated**: 2025-10-25  
**Status**: ✅ Ready to Run

