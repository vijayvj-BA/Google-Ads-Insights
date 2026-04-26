import requests
from http.server import HTTPServer, BaseHTTPRequestHandler
import webbrowser
import json

# Replace with your credentials
CLIENT_ID = '674497354559-7viogvh24bmc3b4tibhqlqbk6i17b31m.apps.googleusercontent.com'
CLIENT_SECRET = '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'

class OAuthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<html><body><h1>Authorization successful! You can close this window.</h1></body></html>')
        
        # Extract authorization code from URL
        if 'code=' in self.path:
            auth_code = self.path.split('code=')[1].split('&')[0]
            self.server.auth_code = auth_code

def get_refresh_token():
    # Step 1: Get authorization URL
    auth_url = f"https://accounts.google.com/o/oauth2/auth?client_id={CLIENT_ID}&response_type=code&scope=https://www.googleapis.com/auth/adwords&redirect_uri=http://localhost:8080&access_type=offline&prompt=consent"
    
    # Step 2: Start local server to capture callback
    server = HTTPServer(('localhost', 8080), OAuthHandler)
    server.auth_code = None
    
    print("Opening browser for authorization...")
    webbrowser.open(auth_url)
    
    print("Waiting for authorization...")
    while server.auth_code is None:
        server.handle_request()
    
    server.server_close()
    
    # Step 3: Exchange authorization code for tokens
    token_url = "https://oauth2.googleapis.com/token"
    data = {
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'code': server.auth_code,
        'grant_type': 'authorization_code',
        'redirect_uri': 'http://localhost:8080'
    }
    
    response = requests.post(token_url, data=data)
    tokens = response.json()
    
    print(f"Refresh Token: {tokens['refresh_token']}")
    return tokens['refresh_token']

if __name__ == "__main__":
    get_refresh_token()