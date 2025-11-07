# AI Email Threat Detection System

A FastAPI-based web application that uses AI to analyze and detect potential threats in email content. The system evaluates emails for malicious intent and provides threat scores, categorization, and actionable recommendations.

## Features

- **AI-Powered Analysis**: Uses OpenAI's language model to analyze email content for potential threats
- **Threat Categorization**: Classifies emails as either "malicious" or "benign"
- **Threat Scoring**: Provides a numerical threat score (0-100) for each analyzed email
- **Actionable Recommendations**: Suggests specific actions users should take (delete, ignore, report)
- **REST API**: Simple HTTP endpoint for uploading and analyzing email files
- **FastAPI Framework**: High-performance, easy-to-use web framework with automatic API documentation

## Project Structure

```
├── app/
│   ├── main.py          # FastAPI application and API endpoints
│   └── ai.py            # AI analysis logic and threat detection
├── requirements.txt     # Python dependencies
├── .env                # Environment variables and configuration
├── .gitignore          # Git ignore rules
├── email.txt           # Sample malicious email for testing
└── email2.txt          # Sample benign email for testing
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-directory>
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   - Copy the `.env` file and configure your API keys
   - Set up your database connection if needed

## Configuration

The application requires several environment variables to be set in the `.env` file:

```env
# AI API Configuration
AI_API_KEY=your_openai_api_key
AI_API_KEY_2=your_openrouter_api_key

# Database Configuration (if using)
DB_URL=mysql+pymysql://username:password@localhost:3306/database_name

# Security Configuration
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_SECRET_KEY=your_refresh_secret_key
REFRESH_TOKEN_EXPIRE_DAYS=30

# Admin Configuration
ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=your_admin_password
```

## Usage

### Running the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn app.main:app --reload
```

The application will be available at `http://localhost:8000`

### API Documentation

Once running, you can access:
- **Interactive API Documentation**: `http://localhost:8000/docs`
- **Alternative API Documentation**: `http://localhost:8000/redoc`

### API Endpoint

#### POST `/`

Analyze an email file for potential threats.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: File upload containing email content

**Response:**
```json
{
  "summary": "Analysis summary of the email content",
  "recommendation": "Recommended action (delete, ignore, report to sys admin)",
  "category": "malicious" | "benign",
  "threat_score": 85.5
}
```

**Example using curl:**
```bash
curl -X POST "http://localhost:8000/" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@email.txt"
```

### Testing

The project includes sample email files for testing:
- `email.txt`: Sample malicious email (phishing attempt)
- `email2.txt`: Sample benign email (legitimate meeting reminder)

## Technology Stack

- **Backend**: FastAPI
- **AI/ML**: OpenAI API with Microsoft MAI-DS-R1 model
- **Database**: MySQL (via PyMySQL)
- **Authentication**: JWT tokens with bcrypt
- **Environment Management**: python-dotenv

## Security Features

- Environment variable protection
- JWT-based authentication system
- Password hashing with bcrypt
- Secure API key management
- SQL injection protection via SQLAlchemy

## Development

### Adding New Features

1. **New AI Models**: Modify the `get_threat_data` function in `app/ai.py`
2. **New Endpoints**: Add new route handlers in `app/main.py`
3. **Database Models**: Define new models in the appropriate modules
4. **Authentication**: Extend the JWT system as needed

### Testing AI Models

To test different AI models or modify the analysis prompts:
1. Update the model name in the `client.chat.completions.parse` call
2. Modify the system prompt in the messages array
3. Adjust the `ThreatResponse` model structure if needed

## API Keys

This project uses two AI API keys:
1. **AI_API_KEY**: Primary OpenAI API key
2. **AI_API_KEY_2**: Secondary OpenRouter API key

Both are configured to use the OpenRouter endpoint with the Microsoft MAI-DS-R1 model.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is part of an academic research project (FYP - Final Year Project).

## Support

For issues or questions related to this project, please contact the development team.

## Sample Analysis Results

### Malicious Email Analysis
```json
{
  "summary": "This email appears to be a phishing attempt targeting user account credentials",
  "recommendation": "Delete email immediately and do not click any links",
  "category": "malicious",
  "threat_score": 92.5
}
```

### Benign Email Analysis
```json
{
  "summary": "This is a legitimate meeting reminder email from a known sender",
  "recommendation": "Safe to read and attend the meeting as scheduled",
  "category": "benign",
  "threat_score": 15.0
}