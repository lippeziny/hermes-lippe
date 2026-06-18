
from flask import Flask
import threading
import os

app = Flask(__name__)

@app.route('/')
def health_check():
    return 'Hermes Agent is Online!', 200

def run_server():
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)

if __name__ == '__main__':
    # Run the dummy server in a background thread
    threading.Thread(target=run_server, daemon=True).start()
    print("Dummy server started to keep Render alive.")
