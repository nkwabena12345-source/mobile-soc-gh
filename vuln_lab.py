from flask import Flask, request
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>GH0ST VULN LAB</h1><a href='/search?q=<script>alert(1)</script>'>XSS</a> | <a href='/invite?invite=123&gold=lottery'>SCAM</a>"

@app.route('/search')
def search():
    q = request.args.get('q','')
    return f"<h2>Search: {q}</h2>"

@app.route('/invite')
def invite():
    return f"<h1>SCAM PAGE {request.args.get('invite','')}</h1>"

app.run(host="127.0.0.1", port=5003, debug=False)
