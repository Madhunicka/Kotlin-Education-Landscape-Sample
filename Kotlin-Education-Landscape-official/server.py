import http.server
import socketserver
import json
import csv
import os

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_POST(self):
        if self.path == '/api/save':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
               
                all_data = json.loads(post_data.decode('utf-8'))
                
                json_path = os.path.join(DIRECTORY, "data", "processed_landscape_data.json")
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(all_data, f, indent=2)
                
              
                manual_courses = [d for d in all_data if d.get('Source') == 'Manual']
                csv_path = os.path.join(DIRECTORY, "data", "manual_courses.csv")
                
                if manual_courses:
                    headers = ["University","Course Title","Focus Area","Level","Location","Country","Region","Category","Platform","Source","Latitude","Longitude","Links","Description"]
                    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
                        writer = csv.DictWriter(f, fieldnames=headers, extrasaction='ignore')
                        writer.writeheader()
                        writer.writerows(manual_courses)
                else:
                    if os.path.exists(csv_path):
                        open(csv_path, 'w').close()
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"status": "success", "message": "Saved successfully!"}).encode('utf-8'))
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"status": "error", "message": str(e)}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

def start_server():
    os.chdir(DIRECTORY)
 
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        print("Server is listening for frontend saves on /api/save")
        httpd.serve_forever()

if __name__ == "__main__":
    start_server()
