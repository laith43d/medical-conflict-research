# Medicine Conflict Checker API

A demonstration Flask API that checks for potential conflicts between multiple medicines using DSPy and Google's Gemini 2.5 Pro.

**⚠️ DISCLAIMER: This is a demonstration project only. Do NOT use this for actual medical decisions. Always consult healthcare professionals for medical advice.**

## Features

- Check for conflicts between multiple medicines
- RESTful API built with Flask
- AI-powered analysis using Google Gemini 2.5 Pro via DSPy
- Structured responses using Pydantic models
- Interactive Swagger/OpenAPI documentation

## Setup

### Option 1: Docker (Recommended)

The easiest way to run the application is using Docker:

1. Copy the environment file and add your API key:
```bash
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

2. Run with Docker Compose:
```bash
docker compose up -d
```

3. Access the interactive API documentation:
```
http://localhost:5001/api/docs
```

For detailed Docker deployment instructions, see [DOCKER.md](DOCKER.md).

### Option 2: Local Python Installation

1. Install dependencies:
```bash
pip install -e .
```

2. Set up your Google AI Studio API key:
```bash
export GOOGLE_API_KEY="your-api-key-here"
```

3. Run the application:
```bash
python app.py
```

4. Access the interactive API documentation:
```
http://localhost:5001/api/docs
```

## API Usage

### Interactive Documentation

Visit `http://localhost:5000/api/docs` in your browser to access the interactive Swagger UI where you can:
- View all available endpoints
- See request/response schemas
- Try out the API directly from the browser

### Check Medicine Conflicts

**Endpoint:** `POST /api/check-conflicts`

**Request Body:**
```json
{
  "medicines": ["Medicine A", "Medicine B", "Medicine C"]
}
```

**Response:**
```json
{
  "has_conflicts": true,
  "conflicts": [
    {
      "medicines": ["Medicine A", "Medicine B"],
      "severity": "moderate",
      "description": "Description of the conflict",
      "recommendation": "Recommendation for handling"
    }
  ],
  "analysis_summary": "Overall summary of the analysis"
}
```

## Project Structure

- `app.py` - Flask application and API endpoints
- `models.py` - Pydantic models for request/response
- `conflict_checker.py` - DSPy module for medicine conflict checking
- `config.py` - Configuration and DSPy setup

## License

MIT
