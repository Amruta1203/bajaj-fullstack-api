
#!/usr/bin/env python3
"""
Test script for the BFHL API
Run this script to test all the examples from the question paper
"""

import requests
import json

# Replace with your actual API URL when deployed
API_URL = "http://localhost:5000/bfhl"  # Local testing
# API_URL = "https://your-app.vercel.app/bfhl"  # Production URL

def test_api(data, description):
    """Test the API with given data"""
    print(f"\n{'='*50}")
    print(f"Testing: {description}")
    print(f"Input: {data}")

    try:
        response = requests.post(API_URL, json={"data": data})
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print("Response:")
            print(json.dumps(result, indent=2))
        else:
            print(f"Error: {response.text}")

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API. Make sure it's running!")
    except Exception as e:
        print(f"Error: {e}")

def main():
    print("BFHL API Test Script")
    print("Make sure your API is running before executing these tests")

    # Test GET request first
    try:
        response = requests.get(API_URL)
        print(f"\nGET Request Test:")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except:
        print("GET request failed")

    # Example A
    test_api(
        ["a", "1", "334", "4", "R", "$"],
        "Example A from question paper"
    )

    # Example B
    test_api(
        ["2", "a", "y", "4", "&", "-", "*", "5", "92", "b"],
        "Example B from question paper"
    )

    # Example C
    test_api(
        ["A", "ABcD", "DOE"],
        "Example C from question paper"
    )

    # Additional test cases
    test_api(
        ["1", "2", "3", "a", "b", "@", "#"],
        "Mixed simple case"
    )

    test_api(
        [],
        "Empty array test"
    )

if __name__ == "__main__":
    main()
