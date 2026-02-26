# Railway Deployment Configuration

This app is configured to work with Railway's MySQL service automatically.

## Environment Variables

Railway automatically provides these environment variables:
- `MYSQLHOST` - Database host
- `MYSQLUSER` - Database user  
- `MYSQLPASSWORD` - Database password
- `MYSQLDATABASE` - Database name
- `MYSQLPORT` - Database port

**No additional configuration needed!** The app will automatically detect and use these variables.

## Deployment Steps

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Ready for Railway deployment"
   git push origin main
   ```

2. **Connect to Railway**
   - Go to Railway.app
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Add MySQL Service**
   - In Railway project, click "New"
   - Select "Database" > "MySQL"
   - Railway automatically links environment variables

4. **Configure Build**
   Railway auto-detects Python and uses:
   - Build: `pip install -r requirements.txt`
   - Start: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

5. **Deploy**
   - Railway automatically deploys on push
   - Wait for build to complete
   - Database tables are created automatically on first run

## File Structure for Railway

```
.
├── app.py                      # Main application (entry point)
├── config.py                   # ✅ Reads Railway env vars
├── database.py                 # Database operations
├── database_schema.sql         # ✅ Tables created automatically
├── requirements.txt            # Python dependencies
├── designer_dashboard.py       # Designer features
├── client_dashboard.py         # Client features
├── auth.py                     # Authentication
└── utils.py                    # Helper functions
```

## What Happens on First Deploy

1. Railway starts MySQL service
2. Sets environment variables automatically
3. App connects using `MYSQLHOST`, `MYSQLUSER`, etc.
4. Database tables are created automatically from `database_schema.sql`
5. Upload directories are created
6. App is ready to use!

## Troubleshooting

### Database Connection Issues
- Check Railway logs: `railway logs`
- Verify MySQL service is running in Railway dashboard
- Ensure environment variables are set (check Railway > Variables)

### Tables Not Creating
- Check logs for SQL errors
- Verify `database_schema.sql` is included in deployment
- Railway may need a few minutes on first deploy

### Port Issues
Railway automatically sets `$PORT` environment variable. The app uses:
```python
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

## Local vs Railway

**Local Development:**
- Uses `.streamlit/secrets.toml`
- localhost MySQL

**Railway Deployment:**
- Uses environment variables (MYSQLHOST, etc.)
- Railway MySQL service
- No secrets.toml needed!

## Success Indicators

✅ Build completes without errors
✅ Database connection successful (check logs)
✅ Tables created automatically
✅ App accessible at Railway URL
✅ Can create designer account
✅ Can login and use features

## Additional Configuration

If you need custom settings, add these environment variables in Railway:

```bash
# Optional: Custom cookie settings
COOKIE_NAME=my_session_name
COOKIE_KEY=my_secret_key_here
COOKIE_EXPIRY_DAYS=30
```

Railway dashboard → Project → Variables → Add Variables

---

**Ready to deploy!** Just push to GitHub and connect to Railway. 🚀
