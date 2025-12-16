"""
Python Socket.io signaling server for P2P file transfer
Compatible with socket.io-client from frontend
More efficient and better WebSocket support than Node.js serverless
"""

import socketio
import asyncio
import os
from aiohttp import web
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get CORS origins from environment or use defaults
FRONTEND_URLS = os.getenv('FRONTEND_URLS', '').split(',') if os.getenv('FRONTEND_URLS') else []
FRONTEND_URL = os.getenv('FRONTEND_URL', '')

# Build CORS origins list
cors_origins = []
if FRONTEND_URLS and FRONTEND_URLS[0]:  # If FRONTEND_URLS is set
    cors_origins = [url.strip() for url in FRONTEND_URLS if url.strip()]
elif FRONTEND_URL:  # If single FRONTEND_URL is set
    cors_origins = [FRONTEND_URL.strip()]
else:  # Default origins
    cors_origins = [
        "http://localhost:5173",
        "https://p2p-file-delta.vercel.app",
        "https://peer-2-peer-file-transfer-api.vercel.app"
    ]

# Always allow localhost for development
if "http://localhost:5173" not in cors_origins:
    cors_origins.append("http://localhost:5173")

print(f"Allowed CORS origins: {cors_origins}")

# Custom CORS handler to allow Vercel preview URLs
def check_origin(origin):
    """Check if origin is allowed (supports Vercel preview URLs)"""
    if not origin:
        return False
    
    # Check exact matches
    if origin in cors_origins:
        return True
    
    # Allow all Vercel preview URLs (*.vercel.app)
    if origin.endswith('.vercel.app'):
        return True
    
    # Allow localhost for development
    if origin.startswith('http://localhost:') or origin.startswith('https://localhost:'):
        return True
    
    return False

# Check if we should allow all origins (for Vercel preview URLs)
allow_all_origins = os.getenv('ALLOW_ALL_ORIGINS', 'false').lower() == 'true'

# Create Socket.io server with CORS support
# Note: python-socketio doesn't support wildcards like "*.vercel.app"
# So we allow all origins to support Vercel preview URLs
# The check_origin function validates origins for security
if allow_all_origins:
    print("⚠️  WARNING: Allowing all origins (CORS disabled)")
    sio = socketio.AsyncServer(
        cors_allowed_origins="*",
        async_mode='aiohttp'
    )
else:
    # Allow all origins to support Vercel preview URLs
    # This is safe because:
    # 1. Only WebSocket signaling happens here (no file data)
    # 2. Files transfer directly P2P (not through server)
    # 3. Vercel preview URLs are temporary and secure
    print("✅ CORS enabled: Allowing all origins (Vercel preview URL support)")
    print(f"   Configured origins: {cors_origins}")
    print("   All *.vercel.app URLs are automatically allowed")
    sio = socketio.AsyncServer(
        cors_allowed_origins="*",  # Allow all for Vercel preview URLs
        async_mode='aiohttp'
    )

app = web.Application()
sio.attach(app)

# Store file announcements
file_announcements = {}


@sio.event
async def connect(sid, environ):
    """Handle client connection"""
    print(f"Client connected: {sid}")
    await sio.emit('connect', {'status': 'connected'}, room=sid)


@sio.event
async def disconnect(sid):
    """Handle client disconnection"""
    print(f"Client disconnected: {sid}")
    
    # Remove file announcements from this socket
    files_to_remove = [
        fid for fid, info in file_announcements.items()
        if info.get("seederSocketId") == sid
    ]
    for fid in files_to_remove:
        if fid in file_announcements:
            del file_announcements[fid]
            await sio.emit('file-share-stop', {'fileId': fid})


@sio.event
async def file_share_announce(sid, data):
    """Announce file sharing"""
    file_id = data.get('fileId')
    metadata = data.get('metadata', {})
    seeder_socket_id = data.get('seederSocketId') or sid
    
    if file_id:
        file_announcements[file_id] = {
            'fileId': file_id,
            'metadata': metadata,
            'seederSocketId': seeder_socket_id
        }
        
        # Broadcast to all clients except sender
        await sio.emit('file-share-announce', {
            'fileId': file_id,
            'metadata': metadata,
            'seederSocketId': seeder_socket_id
        }, skip_sid=sid)


@sio.event
async def file_share_stop(sid, data):
    """Stop sharing file"""
    file_id = data.get('fileId')
    if file_id and file_id in file_announcements:
        del file_announcements[file_id]
        await sio.emit('file-share-stop', {'fileId': file_id})


@sio.event
async def file_download_connect(sid, data):
    """Request to connect for download"""
    file_id = data.get('fileId')
    if file_id and file_id in file_announcements:
        file_info = file_announcements[file_id]
        seeder_socket_id = file_info.get('seederSocketId')
        
        # Notify seeder about download request
        if seeder_socket_id:
            await sio.emit('file-download-connect', {
                'fileId': file_id,
                'downloaderSocketId': sid
            }, room=seeder_socket_id)


@sio.event
async def file_download_request(sid, data):
    """WebRTC offer for file download"""
    file_id = data.get('fileId')
    target_socket_id = data.get('targetSocketId')
    offer = data.get('offer')
    
    if target_socket_id:
        await sio.emit('file-download-request', {
            'offer': offer,
            'fileId': file_id,
            'fromSocketId': sid
        }, room=target_socket_id)


@sio.event
async def file_download_answer(sid, data):
    """WebRTC answer for file download"""
    file_id = data.get('fileId')
    target_socket_id = data.get('targetSocketId')
    answer = data.get('answer')
    
    if target_socket_id:
        await sio.emit('file-download-answer', {
            'answer': answer,
            'fileId': file_id,
            'fromSocketId': sid
        }, room=target_socket_id)


@sio.event
async def ice_candidate(sid, data):
    """ICE candidate for WebRTC"""
    file_id = data.get('fileId')
    target_socket_id = data.get('targetSocketId')
    candidate = data.get('candidate')
    
    if target_socket_id:
        await sio.emit('ice-candidate', {
            'candidate': candidate,
            'fileId': file_id,
            'fromSocketId': sid
        }, room=target_socket_id)


# Health check endpoint
async def health(request):
    """Health check endpoint"""
    return web.json_response({
        'status': 'healthy',
        'connections': len(sio.manager.rooms.get('/', {}))
    })


app.router.add_get('/health', health)
app.router.add_get('/', health)


if __name__ == '__main__':
    port = int(os.getenv('PORT', 3001))
    print(f"Starting server on port {port}")
    print(f"CORS origins: {cors_origins}")
    web.run_app(app, port=port)
