from flask import Flask

app = Flask(__name__)

@app.route('/get', methods=['GET'])
def get_method():
    return "Linux A: GET\n"

@app.route('/post', methods=['POST'])
def post_method():
    return "Linux A: POST\n"

@app.route('/put', methods=['PUT'])
def put_method():
    return "Linux A: PUT\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)