from flask import Flask

# Create Flask application
app = Flask(__name__)

# Route for home page
@app.route("/")
def home():
    return "Hello! Welcome to my Flask Web Application."

# Route for about page
@app.route("/about")
def about():
    return "This is the About page of the Flask App."

# Run the application
if __name__ == "__main__":
    app.run(debug=True)