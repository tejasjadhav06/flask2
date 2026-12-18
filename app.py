from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
	Hello, I am Tejas Jadhav.
	I am an AI Engineer.
	I am purshuing PGCP-AI course at CDAC ACTS Pune.
		"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5500)
