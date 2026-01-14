from flask import Flask, request, jsonify, render_template
from database.DatabaseEngine import engine
from database.DatabaseModels import metadata
from flask_restful import Resource, Api
from dotenv import load_dotenv
from waitress import serve
import os

load_dotenv()

app = Flask(__name__)
api = Api(app)

def initdb():
    metadata.create_all(engine)

@app.route('/')
def hello_world():
    return render_template("index.html")

@app.post('/status')
def status_update():
    content = request.get_json()
    status_type = request.args.get('status_type')
    print(content)
    print(status_type)
    if content:
        return "Updated", 200
    else:
        return "Missing content", 500

class HelloWorld(Resource):
    def get(self, status_number):
        return {'hello': status_number}

api.add_resource(HelloWorld, '/api/<int:status_number>')

if __name__ == '__main__':
    initdb()
    if os.getenv("PRODUCTION").lower() == "true":
        serve(app, host='0.0.0.0', port=5000)
    else:
        app.run(debug=True, host='0.0.0.0', port=5000)
