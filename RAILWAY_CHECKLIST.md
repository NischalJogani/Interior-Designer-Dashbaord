# 🚀 Railway Deployment Checklist

## ✅ Pre-Deployment Checklist

### 1. Railway Setup
- [ ] Railway account created
- [ ] Railway MySQL service created
- [ ] MySQL connection details saved

### 2. Environment Variables (Set in Railway Dashboard)
Railway should automatically provide these from your MySQL service:
- [ ] `MYSQLHOST` (from Railway MySQL service)
- [ ] `MYSQLUSER` (from Railway MySQL service)
- [ ] `MYSQLPASSWORD` (from Railway MySQL service)
- [ ] `MYSQLDATABASE` (from Railway MySQL service)
- [ ] `MYSQLPORT` (from Railway MySQL service)

**Note:** These are automatically injected by Railway when you connect your MySQL service to your app!

### 3. GitHub Repository
- [ ] Code pushed to GitHub
- [ ] Repository is accessible
- [ ] All files committed (railway.json, .streamlit/config.toml, etc.)

### 4. Railway Project Connection
- [ ] Railway project created
- [ ] GitHub repository linked to Railway project
- [ ] MySQL service linked to app service

---

## 🔍 Files Created for Railway

### Configuration Files
✅ **railway.json** - Railway deployment configuration
✅ **.streamlit/config.toml** - Streamlit server settings for Railway
✅ **config.py** - Updated with Railway environment variable detection
✅ **.gitignore** - Updated to include config.toml but exclude secrets.toml

### Documentation
✅ **RAILWAY_DEPLOYMENT.md** - Complete deployment guide
✅ **RAILWAY_CHECKLIST.md** - This checklist

### Helper Scripts
✅ **deploy.sh** - Quick deployment script (optional)

---

## 🚂 Deployment Steps

### Step 1: Commit All Changes
```bash
git add .
git commit -m "Configure for Railway deployment"
git push origin main
```

### Step 2: Create Railway Project
1. Go to [railway.app](https://railway.app)
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Choose your repository

### Step 3: Add MySQL Service
1. In your Railway project, click "New"
2. Select "Database" → "Add MySQL"
3. Railway will automatically set environment variables

### Step 4: Connect Services
1. Go to your app service settings
2. Under "Variables", verify MySQL variables are available
3. They should appear automatically when MySQL service is linked

### Step 5: Deploy
Railway will automatically deploy when you push to GitHub!

---

## 🧪 Testing Deployment

### Check Logs
```bash
railway logs
```

### What to Look For:
✅ `✓ Using Railway MySQL environment variables` - Config loaded correctly
✅ `Database connection established!` - MySQL connected
✅ `Database and tables verified successfully!` - Tables created
✅ `You can now view your Streamlit app in your browser.` - App running

### Common Issues

**Issue: Tables not created**
- Solution: App auto-creates tables on first run. Check logs for errors.

**Issue: Connection timeout**
- Solution: Verify MySQL service is active and linked to app service.

**Issue: Environment variables not found**
- Solution: Ensure MySQL service is linked in Railway dashboard.

**Issue: Port binding error**
- Solution: railway.json uses $PORT variable automatically.

---

## 🎯 Success Indicators

When deployment succeeds, you should see:
1. ✅ Build completed successfully
2. ✅ Deployment active (green status)
3. ✅ Logs show "Database connection established!"
4. ✅ App accessible via Railway URL
5. ✅ Can create admin account and login

---

## 📞 Getting Your App URL

After successful deployment:
```bash
railway open
```

Or find it in Railway dashboard under "Settings" → "Domains"

---

## 🔒 Security Notes

- ✅ secrets.toml is excluded from Git (contains local dev passwords)
- ✅ Railway env vars are secure and not in code
- ✅ passwords are hashed with bcrypt
- ✅ No sensitive data in repository

---

## 🆘 Quick Troubleshooting

### App won't start?
```bash
railway logs --follow
```
Look for Python errors in the output.

### Database connection failed?
Check Railway dashboard:
1. Is MySQL service running?
2. Are services linked?
3. Check "Variables" tab for MYSQL* variables

### Tables missing?
The app auto-creates tables on first run. Check logs for:
- `Created table: users` (etc.)
- If you see errors, check database_schema.sql

---

## 📚 Additional Resources

- Full deployment guide: **RAILWAY_DEPLOYMENT.md**
- Developer guide: **DEVELOPER_GUIDE.md**
- Railway docs: https://docs.railway.app/

---

**Last Updated:** Ready for deployment!
**Status:** All configuration files created ✅
