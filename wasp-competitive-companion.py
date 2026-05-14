import http.server
import json
import os
import sys

PORT = 10045 # Default port for many CP tools

class MyHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        data = json.loads(self.rfile.read(content_length).decode('utf-8'))
        
        problem_name = data['name'].replace(' ', '_')
        # Create a folder for the problem
        os.makedirs("tests", exist_ok=True)
        
        # Save test cases to a JSON for your shell script to use
        for (i, test) in enumerate(data['tests']):
            inputs = test['input']
            outputs = test['output']
            with open(f'tests/{i}.in', 'w') as f:
                f.write(inputs)
            with open(f'tests/{i}.out', 'w') as f:
                f.write(outputs)

        print(f"Captured: {problem_name}")
        self.send_response(200)
        self.end_headers()
        sys.exit()

print(f"Listening on port {PORT}...")
http.server.HTTPServer(('localhost', PORT), MyHandler).serve_forever()
