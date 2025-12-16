# Fix CORS Errors on Render

## Problem
You're getting CORS errors because your Render backend doesn't allow your Vercel frontend URL.

## Quick Fix (2 Options)

### Option 1: Set Environment Variable on Render (Recommended)

1. Go to your Render dashboard
2. Click on your service: `peer-2-peer-file-transfer-api-python`
3. Go to **Environment** tab
4. Click **Add Environment Variable**
5. Add:
   - **Key**: `FRONTEND_URLS`
   - **Value**: `https://p2p-file-4r2bgms2l-namitkumarsingh97s-projects.vercel.app,https://p2p-file-delta.vercel.app`
6. Click **Save Changes**
7. Render will automatically redeploy

**Note:** Replace `p2p-file-4r2bgms2l-namitkumarsingh97s-projects.vercel.app` with your actual Vercel URL.

### Option 2: Allow All Origins (Quick Fix for Testing)

**⚠️ Only for testing! Not recommended for production.**

1. Go to Render dashboard → Your service → Environment
2. Add:
   - **Key**: `ALLOW_ALL_ORIGINS`
   - **Value**: `true`
3. Save and redeploy

This allows any origin to connect (useful for testing multiple preview URLs).

## For Production

Use **Option 1** and include all your frontend URLs:

```
FRONTEND_URLS=https://p2p-file-delta.vercel.app,https://your-custom-domain.com
```

## Verify Fix

After redeploying:
1. Check Render logs - should see: `Allowed CORS origins: [...]`
2. Try connecting from frontend
3. CORS errors should be gone!

## Common Vercel URLs

If you have multiple Vercel deployments, add them all:

```
FRONTEND_URLS=https://p2p-file-delta.vercel.app,https://p2p-file-*.vercel.app
```

Or use wildcard (if your backend supports it):
```
FRONTEND_URLS=https://*.vercel.app
```

