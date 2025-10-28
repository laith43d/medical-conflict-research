"""Flask API for medicine conflict checking."""
from flask import Flask, request, jsonify
from pydantic import ValidationError
import logging
from flasgger import Swagger, swag_from

from config import setup_dspy
from conflict_checker import ConflictChecker
from models import (
    MedicineConflictRequest,
    MedicineConflictResponse,
    ConflictDetail,
    ErrorResponse
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)

# Configure Swagger
swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/apispec.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/api/docs"
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "Medicine Conflict Checker API",
        "description": "API for checking potential conflicts between multiple medicines using AI. "
                      "⚠️ **DISCLAIMER**: This is a demonstration project only. "
                      "Do NOT use this for actual medical decisions. Always consult healthcare professionals.",
        "version": "0.1.0",
        "contact": {
            "name": "API Support",
        }
    },
    "schemes": ["http", "https"],
    "tags": [
        {
            "name": "Health",
            "description": "Health check and status endpoints"
        },
        {
            "name": "Conflicts",
            "description": "Medicine conflict checking endpoints"
        },
        {
            "name": "Info",
            "description": "API information endpoints"
        }
    ]
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

# Initialize DSPy and conflict checker
try:
    setup_dspy()
    conflict_checker = ConflictChecker()
    logger.info("Successfully initialized DSPy and ConflictChecker")
except Exception as e:
    logger.error(f"Failed to initialize: {e}")
    conflict_checker = None


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint.
    ---
    tags:
      - Health
    summary: Check API health status
    description: Returns the health status of the API and its dependencies
    responses:
      200:
        description: API is healthy
        schema:
          type: object
          properties:
            status:
              type: string
              example: healthy
      503:
        description: API is unhealthy
        schema:
          type: object
          properties:
            status:
              type: string
              example: unhealthy
            error:
              type: string
              example: Conflict checker not initialized
    """
    if conflict_checker is None:
        return jsonify({"status": "unhealthy", "error": "Conflict checker not initialized"}), 503
    return jsonify({"status": "healthy"}), 200


@app.route('/api/check-conflicts', methods=['POST'])
def check_conflicts():
    """Check for conflicts between multiple medicines.
    ---
    tags:
      - Conflicts
    summary: Check medicine conflicts
    description: Analyze potential conflicts between multiple medicines using AI
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - medicines
          properties:
            medicines:
              type: array
              items:
                type: string
              minItems: 2
              example: ["Aspirin", "Warfarin", "Ibuprofen"]
              description: List of medicine names to check (minimum 2 required)
    responses:
      200:
        description: Conflict analysis completed successfully
        schema:
          type: object
          properties:
            has_conflicts:
              type: boolean
              description: Whether any conflicts were found
              example: true
            conflicts:
              type: array
              items:
                type: object
                properties:
                  medicines:
                    type: array
                    items:
                      type: string
                    example: ["Aspirin", "Warfarin"]
                  severity:
                    type: string
                    enum: [low, moderate, high, severe]
                    example: high
                  description:
                    type: string
                    example: Both medicines affect blood clotting and may increase bleeding risk
                  recommendation:
                    type: string
                    example: Consult your doctor before combining these medications
            analysis_summary:
              type: string
              example: Found 1 potential high-severity conflict requiring medical attention
            checked_medicines:
              type: array
              items:
                type: string
              example: ["Aspirin", "Warfarin", "Ibuprofen"]
      400:
        description: Invalid request (validation error)
        schema:
          type: object
          properties:
            error:
              type: string
              example: Validation error
            details:
              type: string
              example: At least 2 medicines are required for conflict checking
      500:
        description: Internal server error
        schema:
          type: object
          properties:
            error:
              type: string
              example: Internal server error
            details:
              type: string
      503:
        description: Service unavailable
        schema:
          type: object
          properties:
            error:
              type: string
              example: Service unavailable
            details:
              type: string
              example: Conflict checker not initialized. Please check GOOGLE_API_KEY.
    """
    if conflict_checker is None:
        error = ErrorResponse(
            error="Service unavailable",
            details="Conflict checker not initialized. Please check GOOGLE_API_KEY."
        )
        return jsonify(error.model_dump()), 503
    
    try:
        # Parse and validate request
        request_data = request.get_json()
        if not request_data:
            error = ErrorResponse(
                error="Invalid request",
                details="Request body must be valid JSON"
            )
            return jsonify(error.model_dump()), 400
        
        medicine_request = MedicineConflictRequest(**request_data)
        
        logger.info(f"Checking conflicts for medicines: {medicine_request.medicines}")
        
        # Check for conflicts using DSPy
        analysis = conflict_checker.forward(medicine_request.medicines)
        
        # Convert conflicts to ConflictDetail objects
        conflicts = []
        for conflict in analysis.get("conflicts", []):
            conflicts.append(ConflictDetail(**conflict))
        
        # Create response
        response = MedicineConflictResponse(
            has_conflicts=analysis.get("has_conflicts", False),
            conflicts=conflicts,
            analysis_summary=analysis.get("analysis_summary", ""),
            checked_medicines=medicine_request.medicines
        )
        
        logger.info(f"Analysis complete. Conflicts found: {response.has_conflicts}")
        
        return jsonify(response.model_dump()), 200
        
    except ValidationError as e:
        logger.warning(f"Validation error: {e}")
        error = ErrorResponse(
            error="Validation error",
            details=str(e)
        )
        return jsonify(error.model_dump()), 400
        
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        error = ErrorResponse(
            error="Internal server error",
            details=str(e)
        )
        return jsonify(error.model_dump()), 500


@app.route('/', methods=['GET'])
def index():
    """Root endpoint with API information.
    ---
    tags:
      - Info
    summary: Get API information
    description: Returns basic information about the API and available endpoints
    responses:
      200:
        description: API information
        schema:
          type: object
          properties:
            name:
              type: string
              example: Medicine Conflict Checker API
            version:
              type: string
              example: 0.1.0
            description:
              type: string
              example: Check for conflicts between multiple medicines
            endpoints:
              type: object
              properties:
                health:
                  type: string
                  example: GET /health
                check_conflicts:
                  type: string
                  example: POST /api/check-conflicts
                docs:
                  type: string
                  example: GET /api/docs
            disclaimer:
              type: string
              example: ⚠️ This is a demonstration project. Do NOT use for actual medical decisions.
    """
    return jsonify({
        "name": "Medicine Conflict Checker API",
        "version": "0.1.0",
        "description": "Check for conflicts between multiple medicines",
        "endpoints": {
            "health": "GET /health",
            "check_conflicts": "POST /api/check-conflicts",
            "docs": "GET /api/docs"
        },
        "disclaimer": "⚠️ This is a demonstration project. Do NOT use for actual medical decisions."
    }), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
