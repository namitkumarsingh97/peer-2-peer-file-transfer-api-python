# Python FastAPI WebSocket Signaling Server

This is a more efficient alternative to the Node.js backend, optimized for WebSocket connections and better resource management.

## Why Python FastAPI?

- ✅ **Better WebSocket Support**: Native async/await WebSocket handling
- ✅ **Resource Efficient**: Lower memory footprint than Node.js
- ✅ **Cross-Platform**: Works on Windows, Linux, macOS
- ✅ **Easy Deployment**: Works on Railway, Render, Fly.io, Heroku
- ✅ **Better for Persistent Connections**: Not limited by serverless timeouts

## Installation

```bash
cd backend-python
pip install -r requirements.txt
```

## Running Locally

```bash
python main.py
# Server will start on http://localhost:3001
```

## Environment Variables

Create a `.env` file in `backend-python` directory:

```env
# Server Port
PORT=3001

# Frontend URLs for CORS (comma-separated)
FRONTEND_URLS=http://localhost:5173,https://p2p-file-delta.vercel.app

# Or use single URL
# FRONTEND_URL=https://p2p-file-delta.vercel.app
```

**Note:** If you don't create a `.env` file, defaults will be used:
- Port: `3001`
- CORS origins: localhost and production URLs

Copy `.env.example` to `.env` and customize:
```bash
cp .env.example .env
```

## Environment Variables Setup

### Local Development

1. Copy the example file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and set your values:
   ```env
   PORT=3001
   FRONTEND_URLS=http://localhost:5173
   ```

### Production Deployment

On Render/Fly.io/Railway, set environment variables in dashboard:

**Render:**
- Go to your service → Environment
- Add: `FRONTEND_URLS` = `https://p2p-file-delta.vercel.app`

**Fly.io:**
```bash
flyctl secrets set FRONTEND_URLS="https://p2p-file-delta.vercel.app"
```

**Railway:**
- Go to Variables tab
- Add: `FRONTEND_URLS` = `https://p2p-file-delta.vercel.app`

## Deployment

### Render (FREE - Recommended)
**Free tier includes:**
- ✅ 750 hours/month free
- ✅ WebSocket support
- ✅ Persistent connections
- ✅ Auto-deploy from GitHub

**Steps:**
1. Go to [render.com](https://render.com) and sign up
2. Create new "Web Service"
3. Connect your GitHub repo
4. Settings:
   - **Root Directory**: `backend-python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python main.py`
   - **Environment**: Python 3
5. Deploy!

**Note:** Free tier sleeps after 15 minutes of inactivity, but wakes up automatically on request.

### Fly.io (FREE - Best for Always-On)
**Free tier includes:**
- ✅ 3 shared VMs free
- ✅ Always-on (no sleep)
- ✅ WebSocket support
- ✅ 160GB outbound data/month

**Steps:**
```bash
# Install flyctl
curl -L https://fly.io/install.sh | sh

# Login
flyctl auth login

# Deploy
cd backend-python
flyctl launch
flyctl deploy
```

### Railway (Paid - $5/month after trial)
**Pricing:**
- $5/month for hobby plan
- $20 free credit to start (trial)
- Better performance than free tiers

**Steps:**
1. Go to [railway.app](https://railway.app)
2. Connect GitHub repo
3. Set root directory to `backend-python`
4. Deploy automatically

### Comparison

| Platform | Free Tier | WebSocket | Always-On | Best For |
|----------|-----------|-----------|-----------|----------|
| **Render** | ✅ Yes | ✅ Yes | ❌ Sleeps | Development/Testing |
| **Fly.io** | ✅ Yes | ✅ Yes | ✅ Yes | Production |
| **Railway** | ❌ Paid | ✅ Yes | ✅ Yes | Production |
| **Vercel** | ✅ Yes | ❌ Limited | ❌ Serverless | Frontend only |

## API Endpoints

- `GET /` - Health check
- `GET /health` - Health status  
- `Socket.io /socket.io/` - Main signaling endpoint (compatible with socket.io-client)

## Features

- WebSocket signaling for WebRTC connections
- File announcement broadcasting
- ICE candidate relay
- Automatic cleanup on disconnect
- CORS support for frontend

