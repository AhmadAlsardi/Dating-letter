import mimetypes
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent

class DatingLetterHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path
        if path == '/':
            path = '/index.html'
        target = (ROOT / path.lstrip('/')).resolve()
        if ROOT not in target.parents and target != ROOT:
            self.send_error(403); return
        if not target.exists() or not target.is_file():
            self.send_error(404); return
        data = target.read_bytes()
        mime, _ = mimetypes.guess_type(str(target))
        self.send_response(200)
        content_type = mime or 'application/octet-stream'
        if content_type.startswith('text/'):
            content_type += '; charset=utf-8'
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        print('[Dating Letter]', format % args)

if __name__ == '__main__':
    port = int(os.getenv('PORT', '5000'))
    server = ThreadingHTTPServer(('0.0.0.0', port), DatingLetterHandler)
    print(f'Dating Letter is running at http://127.0.0.1:{port}')
    print('For phone testing on the same Wi-Fi, open http://YOUR-PC-IP:%d' % port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped.')
        server.server_close()
