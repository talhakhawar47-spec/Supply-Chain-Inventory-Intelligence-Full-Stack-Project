"""Shared JSON response helpers."""
from flask import jsonify


def success_response(data=None, message="Success", status_code=200):
    """Standard success payload wrapper."""
    payload = {"message": message, "data": data}
    return jsonify(payload), status_code


def error_response(message="Error", status_code=400):
    """Standard error payload wrapper."""
    return jsonify({"message": message}), status_code
