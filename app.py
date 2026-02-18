from flask import Flask, render_template_string
import redis
import os

app = Flask(__name__)

# Connect to Redis
redis_host = os.environ.get('REDIS_HOST', 'redis')
redis_port = int(os.environ.get('REDIS_PORT', 6379))
cache = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

@app.route('/')
def home():
    # Increment visitor count
    visits = cache.incr('visits')
    
    # Get or set a sample cached value
    cached_message = cache.get('message')
    if not cached_message:
        cached_message = "Welcome to the Flask + Redis Demo!"
        cache.set('message', cached_message)
    
    # HTML template
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask + Redis Demo</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            .container {
                background: rgba(255, 255, 255, 0.1);
                padding: 30px;
                border-radius: 10px;
                backdrop-filter: blur(10px);
            }
            h1 {
                margin-top: 0;
            }
            .stats {
                background: rgba(255, 255, 255, 0.2);
                padding: 20px;
                border-radius: 5px;
                margin: 20px 0;
            }
            .badge {
                display: inline-block;
                background: #4CAF50;
                padding: 5px 15px;
                border-radius: 20px;
                font-size: 14px;
                margin: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Flask + Redis Application</h1>
            <p><strong>{{ message }}</strong></p>
            
            <div class="stats">
                <h2>📊 Application Statistics</h2>
                <p>Total Page Visits: <strong>{{ visits }}</strong></p>
                <p>This counter is stored in Redis cache and persists across container restarts!</p>
            </div>
            
            <h2>🏗️ Architecture</h2>
            <p>This application demonstrates a multi-container Docker setup:</p>
            <ul>
                <li><span class="badge">Flask</span> Python web framework serving this page</li>
                <li><span class="badge">Redis</span> In-memory data store for caching and session management</li>
                <li><span class="badge">Docker</span> Containerization platform</li>
                <li><span class="badge">Docker Compose</span> Multi-container orchestration</li>
            </ul>
            
            <h2>💡 How It Works</h2>
            <p>Every time you refresh this page:</p>
            <ol>
                <li>Flask application receives your request</li>
                <li>App connects to Redis container via Docker network</li>
                <li>Visit counter is incremented in Redis</li>
                <li>Data is cached and returned instantly</li>
            </ol>
            
            <p style="margin-top: 30px; font-size: 12px; opacity: 0.8;">
                Built for SYS265 Docker Project | Alejandra Jimenez
            </p>
        </div>
    </body>
    </html>
    '''
    
    return render_template_string(html, visits=visits, message=cached_message)

@app.route('/reset')
def reset():
    cache.set('visits', 0)
    return 'Counter reset! <a href="/">Go back</a>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
