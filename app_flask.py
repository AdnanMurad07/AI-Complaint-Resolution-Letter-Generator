from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from utils import generate_resolution_letter

app = Flask(__name__)
CORS(app)


@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/generate-letter', methods=['POST'])
def generate_letter():
    try:
        data = request.get_json()

        required_fields = ['customer_name', 'company_name', 'complaint', 'resolution']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        letter = generate_resolution_letter(
            data['customer_name'],
            data['company_name'],
            data['complaint'],
            data['resolution']
        )
        
        return jsonify({'letter': letter})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
