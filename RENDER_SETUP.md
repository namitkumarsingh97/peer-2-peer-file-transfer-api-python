# Render Deployment Guide

## Step-by-Step Setup

### 1. Create Account
- Go to [render.com](https://render.com)
- Sign up with GitHub (recommended)

### 2. Create New Web Service
- Click "New +" button
- Select "Web Service"
- Connect your GitHub repository

### 3. Configure Settings

Fill in these fields:

#### Basic Settings
- **Name**: `p2p-file-transfer-backend` (or any name you like)
- **Region**: Choose closest to you (e.g., `Oregon (US West)`)
- **Branch**: `main` (or your default branch)
- **Root Directory**: `backend-python` ⚠️ **Important!**

#### Build & Deploy
- **Runtime**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python main.py` ⚠️ **This is what you need!**

#### Environment Variables (Optional)
Click "Advanced" → "Add Environment Variable":
- **Key**: `FRONTEND_URLS`
- **Value**: `https://p2p-file-delta.vercel.app`

Or for local development:
- **Key**: `FRONTEND_URLS`
- **Value**: `http://localhost:5173`

### 4. Deploy
- Click "Create Web Service"
- Render will automatically:
  - Install Python dependencies
  - Build your app
  - Start the server

### 5. Get Your URL
After deployment, Render will give you a URL like:
```
https://p2p-file-transfer-backend.onrender.com
```

### 6. Update Frontend
Update your frontend `.env` or Vercel environment variables:
```env
VITE_SOCKET_URL=https://p2p-file-transfer-backend.onrender.com
```

## Render Settings Summary

| Field | Value |
|-------|-------|
| **Root Directory** | `backend-python` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python main.py` |
| **Environment** | `Python 3` |

## Troubleshooting

### "Module not found" error
- Make sure **Root Directory** is set to `backend-python`
- Check that `requirements.txt` exists in `backend-python/`

### Port error
- Render automatically sets `PORT` environment variable
- Our code reads it: `port = int(os.getenv('PORT', 3001))`
- No need to set PORT manually

### CORS errors
- Add `FRONTEND_URLS` environment variable in Render
- Set it to your frontend URL: `https://p2p-file-delta.vercel.app`

### Service sleeping
- Free tier sleeps after 15 min inactivity
- First request after sleep takes ~30 seconds to wake up
- This is normal for free tier

## Production Tips

1. **Always-On**: Upgrade to paid plan ($7/month) for always-on service
2. **Custom Domain**: Add your own domain in Render settings
3. **Logs**: View logs in Render dashboard → Logs tab
4. **Health Check**: Your app has `/health` endpoint for monitoring

## Quick Reference

**Start Command (copy this exactly):**
```
python main.py
```

**Build Command:**
```
pip install -r requirements.txt
```

**Root Directory:**
```
backend-python
```

