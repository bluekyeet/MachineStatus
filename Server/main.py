from flask import Flask, request, jsonify
app = Flask(__name__)
@app.route('/')
def hello_world():
    return 'Hello World!'

@app.post('/status')
def status_update():
    content = request.get_json()
    print(content)
    if content:
        return jsonify({'status': 'ok'})
    else:
        return jsonify({'status': 'error'})
    


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
