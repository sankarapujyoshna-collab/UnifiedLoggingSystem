from flask import Flask, request, jsonify
from logger_util import generate_log

app = Flask(__name__)

@app.route('/log', methods=['POST'])
def create_log():

    data = request.json

    module_name = data.get("module")
    event_type = data.get("event")
    payload = data.get("data")

    if not module_name or not event_type:
        return jsonify({
            "error": "Missing required fields"
        }), 400

    log = generate_log(module_name, event_type, payload)

    return jsonify({
        "message": "Log stored successfully",
        "log": log
    })

if __name__ == '__main__':
    app.run(debug=True)