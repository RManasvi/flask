# Import Flask class from flask package
from flask import Flask, render_template

# Create a Flask application instance
# __name__ tells Flask where this file is located
app = Flask(__name__)  

# Define route for homepage URL "/"
# When user visits "/", this function will run
@app.route('/')  

# Function that handles the request
def hello_world():
    # Return response sent to browserS
    # return 'hello,world'  
    return render_template('index.html')
# Check if this file is executed directly
# (not imported as a module)
if __name__ == "__main__":  

    # Start development server
    # debug=True enables auto-reload + error messages
    app.run(debug=True)
    # app.run(debug=True, port=8000)

