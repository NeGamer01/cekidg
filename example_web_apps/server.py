import sys
import os
import json
from pathlib import Path

# Add the top-level directory (api-cek-id-game) to the system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, jsonify, render_template, request, send_from_directory
from example_web_apps.api.apiCheckIdGame import apiCheckIdGame

app = Flask(__name__, template_folder='views', static_folder='views')
DOCS_CONFIG_PATH = Path(__file__).resolve().parent / 'views' / 'docs' / 'insomnia.json'


def request_origin():
    proto = request.headers.get('x-forwarded-proto', request.scheme)
    host = request.headers.get('x-forwarded-host', request.host)
    return f'{proto}://{host}'


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/views/docs/insomnia.json', methods=['GET'])
def docs_insomnia_json():
    with DOCS_CONFIG_PATH.open(encoding='utf-8') as config_file:
        config = json.load(config_file)

    api_url = f'{request_origin().rstrip("/")}/api/'
    for resource in config.get('resources', []):
        if resource.get('_type') == 'environment':
            resource.setdefault('data', {})['API_VERCEL'] = api_url

    response = jsonify(config)
    response.headers['Cache-Control'] = 'no-store'
    return response


@app.route('/docs/<path:filename>', methods=['GET'])
def docs_static_alias(filename):
    return send_from_directory(DOCS_CONFIG_PATH.parent, filename)


app.register_blueprint(apiCheckIdGame, url_prefix='/api')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
