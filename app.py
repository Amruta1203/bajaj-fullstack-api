
from flask import Flask, request, jsonify
from flask_cors import CORS
import re
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# TODO: Replace these with your actual details
USER_DETAILS = {
    "full_name": "john_doe",  # Replace with your full name in lowercase with underscore
    "birth_date": "17091999",  # Replace with your birth date in DDMMYYYY format
    "email": "john@xyz.com",   # Replace with your actual email
    "roll_number": "ABCD123"   # Replace with your actual roll number
}

@app.route('/bfhl', methods=['POST', 'GET'])
def bfhl():
    if request.method == 'GET':
        # For GET requests, return operation_code as specified
        return jsonify({"operation_code": 1}), 200

    try:
        # Validate request data
        if not request.json or 'data' not in request.json:
            return jsonify({
                "is_success": False,
                "error": "Invalid request. 'data' field is required."
            }), 400

        data = request.json.get('data', [])

        # Validate that data is a list
        if not isinstance(data, list):
            return jsonify({
                "is_success": False,
                "error": "'data' must be an array."
            }), 400

        # Initialize response structure
        response = {
            "is_success": True,
            "user_id": f"{USER_DETAILS['full_name']}_{USER_DETAILS['birth_date']}",
            "email": USER_DETAILS['email'],
            "roll_number": USER_DETAILS['roll_number'],
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": ""
        }

        # Process each item in data
        sum_numbers = 0
        all_alphabets = []

        for item in data:
            item_str = str(item)

            # Check if it's a pure number
            if item_str.isdigit():
                num = int(item_str)
                sum_numbers += num
                if num % 2 == 0:
                    response["even_numbers"].append(item_str)
                else:
                    response["odd_numbers"].append(item_str)

            # Check if it's pure alphabetic
            elif item_str.isalpha():
                response["alphabets"].append(item_str.upper())
                # Collect individual characters for concatenation
                for char in item_str:
                    all_alphabets.append(char.lower())

            # Check for mixed alphanumeric (contains both letters and numbers)
            elif re.match(r'^[a-zA-Z0-9]+$', item_str) and any(c.isalpha() for c in item_str) and any(c.isdigit() for c in item_str):
                # This is alphanumeric - treat as alphabet for output
                response["alphabets"].append(item_str.upper())
                # Extract only alphabetic characters for concatenation
                for char in item_str:
                    if char.isalpha():
                        all_alphabets.append(char.lower())

            # Everything else is special character
            else:
                response["special_characters"].append(item_str)

        # Set sum as string
        response["sum"] = str(sum_numbers)

        # Create concatenation string (reverse order with alternating caps)
        if all_alphabets:
            # Reverse the alphabets
            reversed_alphabets = all_alphabets[::-1]
            concat_result = ""
            for i, char in enumerate(reversed_alphabets):
                if i % 2 == 0:  # Even index (0, 2, 4...) - uppercase
                    concat_result += char.upper()
                else:  # Odd index (1, 3, 5...) - lowercase
                    concat_result += char.lower()
            response["concat_string"] = concat_result

        return jsonify(response), 200

    except Exception as e:
        return jsonify({
            "is_success": False,
            "error": f"Internal server error: {str(e)}"
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()}), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "Method not allowed"}), 405

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
