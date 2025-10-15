
from http.server import BaseHTTPRequestHandler, HTTPServer
import json




data = [
    {"id": 1, "name": "sam larry", "track": "AI Developer"},
    {"id": 2, "name": "Bolatito", "track": "AI Developer" }
]




class BasicAPI(BaseHTTPRequestHandler):
    def send_data(self, payload, status):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload, indent=2).encode())



    def do_GET(self):
        if self.path == '/':
            self.send_data(data, 200)
        else:
            try:
                record_id = int(self.path.strip("/"))
                record = next((item for item in data if item["id"] == record_id), None)
                if record:
                    self.send_data(record, status= 200)
                else: self.send_data({"error": "Record not found"}, status = 404)
        
            except:        
                self.send_data({"error": "Invalid path"}, status=400)




def run():
    HTTPServer(("localhost", 8000), BasicAPI).serve_forever()

print("running")
run()