from flask import Flask, jsonify, request
import os
import time
import random
from datetime import datetime, timezone, timedelta
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        "message": "GAW Mock REST API is running!",
        "endpoints": {
            "daily_mock": "/gaw-daily-mock/{status_code}/{delay}/{path}",
            "monthly_mock": "/gaw-monthly-mock/{status_code}/{delay}/{path}"
        },
        "status": "healthy"
    })

@app.route('/gaw-daily-mock/<status_code_response>/<response_delay>/', defaults={'rest_of_path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
@app.route('/gaw-daily-mock/<status_code_response>/<response_delay>/<path:rest_of_path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def gaw_daily_mock(status_code_response, response_delay, rest_of_path):
    """GAW Daily Mock endpoint with configurable status code and delay"""
    
    logger.info(f"""Request details -> 
                 method: {request.method} 
                 url: {request.url}""")
    
    # Parse status codes and randomly select one
    status_codes = status_code_response.split('-')
    selected_status_code = random.choice(status_codes)
    
    # Parse response delay range and randomly select a value
    delay_range = response_delay.split('-')
    if len(delay_range) == 2:
        min_delay, max_delay = int(delay_range[0]), int(delay_range[1])
        selected_delay = random.randint(min_delay, max_delay)
    else:
        selected_delay = int(response_delay)
    
    utc_minus_5 = timezone(timedelta(hours=-5))
    
    response_body = {
        "timestamp": datetime.now(utc_minus_5).isoformat(),
        "method": request.method,
        "url": str(request.url),
        "path_parameters": {
            "status_code_response": status_code_response,
            "selected_status_code": selected_status_code,
            "response_delay": response_delay,
            "selected_delay": selected_delay
        }
    }
    
    # Apply response delay
    if selected_delay > 0:
        time.sleep(selected_delay)
    
    logger.info(f"Test daily GAW function executed successfully. Selected status code: {selected_status_code}, Selected delay: {selected_delay}s")
    
    return jsonify(response_body), int(selected_status_code)

@app.route('/gaw-monthly-mock/<status_code_response>/<response_delay>/', defaults={'rest_of_path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
@app.route('/gaw-monthly-mock/<status_code_response>/<response_delay>/<path:rest_of_path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def gaw_monthly_mock(status_code_response, response_delay, rest_of_path):
    """GAW Monthly Mock endpoint with configurable status code and delay"""
    
    logger.info(f"""Request details -> 
                 method: {request.method} 
                 url: {request.url}""")
    
    # Parse status codes and randomly select one
    status_codes = status_code_response.split('-')
    selected_status_code = random.choice(status_codes)
    
    # Parse response delay range and randomly select a value
    delay_range = response_delay.split('-')
    if len(delay_range) == 2:
        min_delay, max_delay = int(delay_range[0]), int(delay_range[1])
        selected_delay = random.randint(min_delay, max_delay)
    else:
        selected_delay = int(response_delay)
    
    utc_minus_5 = timezone(timedelta(hours=-5))
    
    response_body = {
        "timestamp": datetime.now(utc_minus_5).isoformat(),
        "method": request.method,
        "url": str(request.url),
        "path_parameters": {
            "status_code_response": status_code_response,
            "selected_status_code": selected_status_code,
            "response_delay": response_delay,
            "selected_delay": selected_delay
        }
    }
    
    # Apply response delay
    if selected_delay > 0:
        time.sleep(selected_delay)
    
    logger.info(f"Test monthly GAW function executed successfully. Selected status code: {selected_status_code}, Selected delay: {selected_delay}s")
    
    return jsonify(response_body), int(selected_status_code)

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Endpoint not found",
        "available_endpoints": ["/", "/gaw-daily-mock/{status_code}/{delay}/{path}", "/gaw-monthly-mock/{status_code}/{delay}/{path}"]
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "error": "Internal server error"
    }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)