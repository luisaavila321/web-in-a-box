from flask import Flask, jsonify

app = Flask(__name__)

student = {
    "student_id": "10992047",
    "course": "IT 3200",
    "message": "My first cloud application!",
    "meme": "It works on my machine."
}

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Web in a Box</title>
        <style>
            body {
                background: #eaf4ef;
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 80px 20px;
            }
            .card {
                background: white;
                padding: 40px;
                border-radius: 15px;
                max-width: 500px;
                margin: auto;
                box-shadow: 0 4px 15px #cccccc;
            }
            h1 { color: #275d38; }
            a { color: #275d38; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Web in a Box</h1>
            <h2>Luisa Avila Ramos</h2>
            <p>UVU Student ID: 10992047</p>
            <p>IT 3200 - Cloud Computing</p>
            <p>Deployed using Docker and AWS EC2</p>
            <a href="/api">View JSON Output</a>
        </div>
    </body>
    </html>
    """

@app.route("/api")
def api():
    return jsonify(student)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
