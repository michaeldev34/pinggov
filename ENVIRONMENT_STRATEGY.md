# 🚀 Pingo Environment Strategy: Test → Staging → Production

## 📋 Overview

This document outlines the complete environment strategy for Pingo, enabling developers to work on features in isolated environments and safely promote them through the pipeline.

---

## 🏗️ Environment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    DEVELOPMENT (Local)                       │
│  - Developer's machine                                       │
│  - Mock data, no external dependencies                       │
│  - Fast iteration, no deployment needed                      │
└────────────────────┬────────────────────────────────────────┘
                     │ git push origin feature-branch
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    TEST ENVIRONMENT                          │
│  - Automated testing, CI/CD pipeline                         │
│  - Separate Supabase project (test-db)                       │
│  - Test data, isolated from staging/production               │
│  - URL: https://pingo-test.vercel.app                        │
└────────────────────┬────────────────────────────────────────┘
                     │ PR approved + tests pass
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  STAGING ENVIRONMENT                         │
│  - Pre-production testing                                    │
│  - Separate Supabase project (staging-db)                    │
│  - Realistic data, mirrors production                        │
│  - URL: https://pingo-staging.vercel.app                     │
│  - Team testing, QA, performance testing                     │
└────────────────────┬────────────────────────────────────────┘
                     │ Final approval + sign-off
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                 PRODUCTION ENVIRONMENT                       │
│  - Live application, real users                              │
│  - Production Supabase project (prod-db)                     │
│  - Real data, backups enabled                                │
│  - URL: https://pingo.app (or your domain)                   │
│  - Monitoring, alerts, incident response                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔧 Environment Configuration

### Environment Variables by Stage

#### Development (Local)
```bash
# .env.local
FLASK_ENV=development
DEBUG=True
SUPABASE_URL=http://localhost:54321  # Local Supabase (optional)
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
SECRET_KEY=dev-secret-key-change-in-production
ENVIRONMENT=development
ENVIRONMENT_LABEL=🔧 DEV
ENVIRONMENT_COLOR=#FF6B6B
```

#### Test Environment
```bash
# .env.test (Vercel)
FLASK_ENV=test
DEBUG=False
SUPABASE_URL=https://test-project.supabase.co
SUPABASE_KEY=test-anon-key-xxx
SECRET_KEY=test-secret-key-xxx
DATABASE_URL=postgresql://test-user:test-pass@test-db:5432/pingo_test
ENVIRONMENT=test
ENVIRONMENT_LABEL=🧪 TEST
ENVIRONMENT_COLOR=#FFA500
```

#### Staging Environment
```bash
# .env.staging (Vercel)
FLASK_ENV=staging
DEBUG=False
SUPABASE_URL=https://staging-project.supabase.co
SUPABASE_KEY=staging-anon-key-xxx
SECRET_KEY=staging-secret-key-xxx
DATABASE_URL=postgresql://staging-user:staging-pass@staging-db:5432/pingo_staging
ENVIRONMENT=staging
ENVIRONMENT_LABEL=🟡 STAGING
ENVIRONMENT_COLOR=#FFD700
```

#### Production Environment
```bash
# .env.production (Vercel)
FLASK_ENV=production
DEBUG=False
SUPABASE_URL=https://prod-project.supabase.co
SUPABASE_KEY=prod-anon-key-xxx
SECRET_KEY=prod-secret-key-xxx
DATABASE_URL=postgresql://prod-user:prod-pass@prod-db:5432/pingo_prod
ENVIRONMENT=production
ENVIRONMENT_LABEL=🟢 PRODUCTION
ENVIRONMENT_COLOR=#00AA00
```

---

## 🎨 Visual Environment Indicators

### Header Banner (Add to all templates)

```html
<!-- Add to base template or each page -->
<div class="environment-banner" style="background-color: {{ environment_color }}; padding: 0.5rem; text-align: center; color: white; font-weight: bold;">
    {{ environment_label }}
</div>
```

### Environment-Specific Styling

```css
/* Development */
.environment-banner.dev {
    background-color: #FF6B6B;
    border-bottom: 3px dashed #FF0000;
}

/* Test */
.environment-banner.test {
    background-color: #FFA500;
    border-bottom: 3px dashed #FF8C00;
}

/* Staging */
.environment-banner.staging {
    background-color: #FFD700;
    border-bottom: 3px dashed #FFA500;
    color: #000;
}

/* Production */
.environment-banner.production {
    background-color: #00AA00;
    border-bottom: 3px solid #008000;
}
```

### Console Logging

```python
# app.py - Add at startup
import os

ENVIRONMENT = os.environ.get('ENVIRONMENT', 'development')
ENVIRONMENT_LABEL = os.environ.get('ENVIRONMENT_LABEL', '🔧 DEV')

print(f"""
╔════════════════════════════════════════╗
║  {ENVIRONMENT_LABEL}                    ║
║  Environment: {ENVIRONMENT.upper()}                  ║
║  Debug Mode: {os.environ.get('DEBUG', 'False')}              ║
╚════════════════════════════════════════╝
""")
```

---

## 🔄 Git Workflow & Branching Strategy

### Branch Naming Convention

```
feature/feature-name          # New features
bugfix/bug-description        # Bug fixes
hotfix/critical-issue         # Critical production fixes
refactor/refactor-description # Code refactoring
docs/documentation-update     # Documentation
test/test-name               # Test improvements
```

### Workflow

```
1. Create feature branch from main
   git checkout -b feature/profile-editing

2. Develop locally
   - Make changes
   - Test with mock data
   - Commit frequently

3. Push to GitHub
   git push origin feature/profile-editing

4. Create Pull Request
   - Describe changes
   - Link to issues
   - Request reviewers

5. Automated Tests Run (GitHub Actions)
   - Linting
   - Unit tests
   - Integration tests
   - Deploy to TEST environment

6. Code Review
   - Team reviews code
   - Requests changes if needed
   - Approves when ready

7. Merge to main
   git merge feature/profile-editing

8. Deploy to STAGING
   - Automatic deployment
   - Run smoke tests
   - Team QA testing

9. Promote to PRODUCTION
   - Manual approval required
   - Deploy to production
   - Monitor for issues
```

---

## 🧪 Test Environment Details

### Purpose
- Automated testing of all features
- Integration testing with test database
- Performance testing
- Security scanning

### Deployment
- **Trigger**: Push to main branch (after PR merge)
- **Duration**: ~5 minutes
- **URL**: https://pingo-test.vercel.app
- **Database**: Separate Supabase project (test-db)

### Test Data
```python
# create_test_data.py
# Automatically run after deployment
- 12 test users (7 personal, 5 business)
- 20 forum posts
- Sample reviews and ratings
- All in Berlin area
```

### Automated Tests
```bash
# Run with: pytest
tests/
├── test_auth.py           # Login, registration, logout
├── test_api.py            # API endpoints
├── test_profiles.py       # Profile viewing and editing
├── test_forum.py          # Forum posts
├── test_map.py            # Map functionality
└── test_security.py       # Security checks
```

### CI/CD Pipeline (GitHub Actions)

```yaml
# .github/workflows/test.yml
name: Test Environment

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run linting
        run: flake8 app.py
      - name: Run tests
        run: pytest tests/
      - name: Deploy to TEST
        run: vercel deploy --prod --token ${{ secrets.VERCEL_TOKEN }}
```

---

## 🟡 Staging Environment Details

### Purpose
- Pre-production testing with realistic data
- Team QA and acceptance testing
- Performance and load testing
- User acceptance testing (UAT)

### Deployment
- **Trigger**: Manual approval from main branch
- **Duration**: ~5 minutes
- **URL**: https://pingo-staging.vercel.app
- **Database**: Separate Supabase project (staging-db)

### Staging Data
```python
# Mirrors production but with test data
- 100+ test users
- 500+ forum posts
- Realistic business data
- Sample reviews and ratings
```

### Testing Checklist
```markdown
## Pre-Production Testing Checklist

### Functionality
- [ ] User registration works
- [ ] Login/logout works
- [ ] Profile editing works
- [ ] Map displays correctly
- [ ] Forum posts display
- [ ] API endpoints respond correctly

### Performance
- [ ] Page load time < 2 seconds
- [ ] API response time < 500ms
- [ ] No memory leaks
- [ ] Database queries optimized

### Security
- [ ] No SQL injection vulnerabilities
- [ ] CSRF protection enabled
- [ ] XSS protection enabled
- [ ] Authentication required for protected routes
- [ ] Rate limiting enabled

### User Experience
- [ ] Mobile responsive
- [ ] All buttons clickable
- [ ] Forms validate correctly
- [ ] Error messages clear
- [ ] Navigation intuitive

### Data Integrity
- [ ] No data loss
- [ ] Transactions atomic
- [ ] Backups working
- [ ] Data consistency maintained
```

---

## 🟢 Production Environment Details

### Purpose
- Live application for real users
- Production data and backups
- Monitoring and alerting
- Incident response

### Deployment
- **Trigger**: Manual approval from staging
- **Duration**: ~5 minutes
- **URL**: https://pingo.app (or your domain)
- **Database**: Production Supabase project (prod-db)

### Production Safeguards

```python
# app.py - Production checks
if ENVIRONMENT == 'production':
    # Enforce HTTPS
    app.config['SESSION_COOKIE_SECURE'] = True
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    
    # Enable CORS restrictions
    CORS_ORIGINS = ['https://pingo.app']
    
    # Rate limiting
    RATE_LIMIT_ENABLED = True
    RATE_LIMIT_REQUESTS = 100
    RATE_LIMIT_PERIOD = 60  # per minute
    
    # Logging
    LOG_LEVEL = 'INFO'
    LOG_TO_FILE = True
```

### Monitoring & Alerts

```yaml
# Monitoring setup
Uptime Monitoring:
  - Service: UptimeRobot
  - Check interval: Every 5 minutes
  - Alert on: Downtime > 5 minutes

Error Tracking:
  - Service: Sentry
  - Alert on: Error rate > 1%
  - Alert on: New error types

Performance Monitoring:
  - Service: New Relic / DataDog
  - Alert on: Response time > 1 second
  - Alert on: CPU > 80%
  - Alert on: Memory > 85%

Database Monitoring:
  - Service: Supabase monitoring
  - Alert on: Query time > 5 seconds
  - Alert on: Connection pool exhausted
  - Alert on: Storage > 90%
```

### Backup & Disaster Recovery

```bash
# Daily backups
- Supabase automated backups (daily)
- Point-in-time recovery enabled
- Backup retention: 30 days
- Test restore: Weekly

# Disaster Recovery Plan
- RTO (Recovery Time Objective): 1 hour
- RPO (Recovery Point Objective): 1 hour
- Failover: Automatic to backup region
- Communication: Status page + email alerts
```

---

## 📊 Deployment Checklist

### Before Deploying to Staging
```markdown
- [ ] All tests passing
- [ ] Code reviewed and approved
- [ ] No console errors
- [ ] No security warnings
- [ ] Documentation updated
- [ ] Database migrations tested
- [ ] Performance acceptable
```

### Before Deploying to Production
```markdown
- [ ] Staging testing complete
- [ ] QA sign-off received
- [ ] Product owner approval
- [ ] Monitoring configured
- [ ] Rollback plan documented
- [ ] Team notified
- [ ] Backup verified
- [ ] Incident response team on standby
```

---

## 🔄 Rollback Procedure

### If Issues Detected in Production

```bash
# 1. Immediate action
- Revert to previous version
- Notify team
- Create incident ticket

# 2. Investigation
- Check logs
- Identify root cause
- Document issue

# 3. Fix & Test
- Fix in feature branch
- Test in staging
- Get approval

# 4. Re-deploy
- Deploy to production
- Monitor closely
- Post-mortem meeting
```

---

## 📈 Environment Promotion Timeline

```
Monday:    Feature development starts
Tuesday:   Code review, merge to main
Wednesday: Deploy to TEST, automated tests run
Thursday:  Deploy to STAGING, team QA testing
Friday:    Final approval, deploy to PRODUCTION
```

---

## 🎯 Developer Quick Reference

### Local Development
```bash
# Setup
git clone https://github.com/michaeldev34/pingo.git
cd pingo
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run locally
python app.py
# Visit http://127.0.0.1:5000

# Test with mock data (no Supabase needed)
# App automatically uses MOCK_USERS and MOCK_POSTS
```

### Create Feature Branch
```bash
git checkout -b feature/your-feature-name
# Make changes
git add .
git commit -m "feat: description of changes"
git push origin feature/your-feature-name
# Create PR on GitHub
```

### View Environments
```
Development:  http://127.0.0.1:5000 (local)
Test:         https://pingo-test.vercel.app
Staging:      https://pingo-staging.vercel.app
Production:   https://pingo.app
```

---

## 🚨 Environment-Specific Debugging

### Development
- Full debug mode enabled
- Detailed error messages
- Mock data available
- No rate limiting

### Test
- Debug mode off
- Detailed logs
- Test data reset daily
- Rate limiting enabled

### Staging
- Debug mode off
- Production-like behavior
- Realistic data
- Full monitoring

### Production
- Debug mode off
- Minimal logging (security)
- Real data
- Full monitoring & alerts

---

## 📞 Support & Escalation

### Issues in Test Environment
- **Owner**: Development team
- **Response**: Immediate
- **Action**: Fix and re-deploy

### Issues in Staging Environment
- **Owner**: QA team + Development team
- **Response**: Within 1 hour
- **Action**: Fix, test, re-deploy

### Issues in Production Environment
- **Owner**: Incident response team
- **Response**: Immediate (5 minutes)
- **Action**: Rollback or hotfix
- **Escalation**: CTO if critical

---

Last Updated: 2025-10-25

