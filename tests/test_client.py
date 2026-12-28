import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl, urlsplit

from sc_google_maps_api import GoogleMapsAPI


class ClientTest(unittest.TestCase):
    def setUp(self):
        test = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                test.sent = parse_qsl(urlsplit(self.path).query)
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps({'requestMetadata': {'status': 'ok'}}).encode())

            def log_message(self, *args):
                pass

        server = HTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)

        self.client = GoogleMapsAPI('key')
        self.client.api_url = f'http://127.0.0.1:{server.server_port}/'

    def test_old_parameter_names_are_sent_under_the_new_ones(self):
        params = {'keyword': 'plumber', 'country': 'US', 'domain': 'com'}
        self.client.scrape(params)

        self.assertEqual(dict(self.sent), {'q': 'plumber', 'gl': 'us', 'domain': 'google.com', 'source': 'python_sdk'})
        self.assertEqual(params, {'keyword': 'plumber', 'country': 'US', 'domain': 'com'})



if __name__ == '__main__':
    unittest.main()
