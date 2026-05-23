from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Configuration
app.config['DEBUG'] = True

@app.route('/')
def index():
    return jsonify({'message': 'Sustainable Essentials API', 'version': '1.0.0'})

@app.route('/api/contact', methods=['POST'])
def contact():
    """Handle contact form submissions"""
    try:
        data = request.get_json()
        
        # Validate data
        if not all([data.get('name'), data.get('email'), data.get('message')]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Process contact information
        # TODO: Send email or save to database
        print(f"Contact form received from {data['name']} ({data['email']}): {data['message']}")
        
        return jsonify({'message': 'Contact form received successfully'}), 200
    
    except Exception as e:
        print(f'Error processing contact form: {str(e)}')
        return jsonify({'error': str(e)}), 500

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get list of sustainable products"""
    products = [
        {'id': 1, 'name': 'Eco Bags', 'description': '100% organic cotton bags', 'price': 29.99},
        {'id': 2, 'name': 'Bamboo Items', 'description': 'Sustainable bamboo products', 'price': 19.99},
        {'id': 3, 'name': 'Solar Lights', 'description': 'Energy-efficient lighting', 'price': 49.99}
    ]
    return jsonify(products)

@app.route('/api/tips', methods=['GET'])
def get_tips():
    """Get sustainability tips"""
    tips = [
        {'id': 1, 'title': 'Reduce Plastic Usage', 'description': 'Switch to reusable bags and containers'},
        {'id': 2, 'title': 'Save Water', 'description': 'Install water-efficient fixtures'},
        {'id': 3, 'title': 'Use Renewable Energy', 'description': 'Switch to solar panels or renewable energy sources'}
    ]
    return jsonify(tips)

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
