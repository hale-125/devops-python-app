
from flask import Flask

# Create our Flask application
app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return "Hello! Welcome to my DevOps project."

# Health check page
@app.route("/health")
def health():
    return {"status": "healthy"}

# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
