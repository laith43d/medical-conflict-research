# Quick Start Guide

## Prerequisites

- Python 3.10 or higher
- Google AI Studio API key (get one at https://makersuite.google.com/app/apikey)

## Installation Steps

### 1. Install Dependencies

Using pip:
```bash
pip install -r requirements.txt
```

Or using the project:
```bash
pip install -e .
```

### 2. Set Up Your API Key

Create a `.env` file or export the environment variable:

**Option A: Using .env file**
```bash
cp .env.example .env
# Edit .env and add your API key
```

**Option B: Export directly**
```bash
export GOOGLE_API_KEY="your-actual-api-key-here"
```

### 3. Run the Application

```bash
python app.py
```

The server will start on `http://localhost:5001`

### 4. Test the API

In another terminal, run the test script:
```bash
python test_api.py
```

Or use curl:
```bash
# Health check
curl http://localhost:5001/health

# Check conflicts
curl -X POST http://localhost:5001/api/check-conflicts \
  -H "Content-Type: application/json" \
  -d '{"medicines": ["Aspirin", "Warfarin"]}'

# Access Swagger documentation
open http://localhost:5001/api/docs
```

## Example API Calls

### Basic Request
```bash
curl -X POST http://localhost:5001/api/check-conflicts \
  -H "Content-Type: application/json" \
  -d '{
    "medicines": ["Aspirin", "Ibuprofen"]
  }'
```

### Multiple Medicines
```bash
curl -X POST http://localhost:5001/api/check-conflicts \
  -H "Content-Type: application/json" \
  -d '{
    "medicines": [
      "Metformin",
      "Lisinopril", 
      "Atorvastatin",
      "Aspirin"
    ]
  }'
```

## Expected Response Format

```json
{
  "has_conflicts": true,
  "conflicts": [
    {
      "medicines": ["Aspirin", "Warfarin"],
      "severity": "high",
      "description": "Both medicines affect blood clotting...",
      "recommendation": "Consult your doctor before combining these medications"
    }
  ],
  "analysis_summary": "Found 1 potential conflict requiring medical attention",
  "checked_medicines": ["Aspirin", "Warfarin"]
}
```

## Troubleshooting

### API Key Issues
If you get a "GOOGLE_API_KEY environment variable not set" error:
- Verify your API key is set: `echo $GOOGLE_API_KEY`
- Make sure to export it in the same terminal session where you run the app
- Or add it to your `.env` file and use a package like `python-dotenv`

### Port Already in Use
If port 5000 is already in use, edit `app.py` and change the port number in the last line:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Changed to 8080
```

### DSPy Connection Issues
- Verify your internet connection
- Check that your Google API key is valid and has the Gemini API enabled
- Try testing the key directly at https://makersuite.google.com/

## ⚠️ Important Reminder

This is a DEMONSTRATION project only. The AI-generated results should NOT be used for actual medical decisions. Always consult qualified healthcare professionals for medical advice.
