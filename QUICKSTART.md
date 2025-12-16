# Quick Start - Python Backend

## Why Python Instead of Node.js?

- ✅ **Better WebSocket Support**: Native async/await handling
- ✅ **Resource Efficient**: Lower memory usage
- ✅ **No Serverless Limits**: Persistent connections (no timeouts)
- ✅ **Cross-Platform**: Works on Windows, Linux, macOS
- ✅ **Socket.io Compatible**: Works with existing frontend

## Local Setup (5 minutes)

```bash
# 1. Install Python 3.8+ if not already installed
python --version

# 2. Install dependencies
cd backend-python
pip install -r requirements.txt

# 3. Run server
python main.py

# Server starts on http://localhost:3001
```

## Test Connection

1. Update frontend `.env`:
   ```env
   VITE_SOCKET_URL=http://localhost:3001
   ```

2. Start frontend:
   ```bash
   cd ../frontend
   npm run dev
   ```

3. Test file sharing - should work without errors!

## Deploy to Render (FREE - Recommended)

Render offers free tier perfect for WebSocket apps:

1. Go to [render.com](https://render.com) and sign up (free)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: `p2p-file-transfer-backend`
   - **Root Directory**: `backend-python` ⚠️ **Important!**
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python main.py` ⚠️ **Copy this exactly!**
   - **Environment Variables** (optional):
     - `FRONTEND_URLS` = `https://p2p-file-delta.vercel.app`
5. Click "Create Web Service"

Render will:
- Auto-detect Python
- Install dependencies
- Set PORT automatically
- Give you a URL like: `https://your-app.onrender.com`

**Note:** Free tier sleeps after 15 min inactivity but wakes automatically.

**See `RENDER_SETUP.md` for detailed step-by-step guide!**

## Deploy to Fly.io (FREE - Always-On)

For always-on service (no sleep):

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

Fly.io gives you:
- Always-on (no sleep)
- 3 free VMs
- 160GB data/month free

## Update Frontend

After deploying, update frontend environment variable:

```env
VITE_SOCKET_URL=https://your-app.railway.app
```

## Troubleshooting

### Port Already in Use
```bash
# Change port in main.py or set environment variable
PORT=3002 python main.py
```

### Connection Refused
- Check backend is running: `curl http://localhost:3001/health`
- Verify CORS origins in `main.py` include your frontend URL
- Check firewall/antivirus isn't blocking port 3001

### Import Errors
```bash
# Make sure you're in backend-python directory
pip install -r requirements.txt
```

## Benefits Over Node.js

| Feature | Node.js (Vercel) | Python (Railway) |
|---------|-----------------|------------------|
| WebSocket Support | Limited | Full Support |
| Connection Timeout | 10-60 seconds | No timeout |
| Memory Usage | Higher | Lower |
| Resource Errors | Common | Rare |
| Deployment | Serverless | Persistent |

## Next Steps

1. Deploy Python backend to Railway/Render/Fly.io
2. Update frontend `VITE_SOCKET_URL`
3. Test file sharing
4. Enjoy stable WebSocket connections! 🎉

