# Voice Assistant Setup Guide

## Project Overview
This is a voice-enabled AI assistant that combines:
- **OpenAI's GPT-4** for intelligent responses
- **OpenAI's Whisper** for speech-to-text conversion
- **OpenAI's TTS** for text-to-speech conversion
- **Flask** backend server
- **HTML/CSS/JavaScript** responsive frontend

## Prerequisites
- Python 3.8+
- OpenAI API key
- Modern web browser with microphone access

## Installation & Configuration

### 1. Environment Variables Setup

Edit the `.env` file and replace the placeholder values with your actual API keys:

```env
# Choose the AI provider:
# AI_PROVIDER=openai
# AI_PROVIDER=ibm
AI_PROVIDER=openai

# Get your OpenAI API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here

# IBM Watson Speech-to-Text configuration
IBM_STT_API_KEY=your_ibm_speech_to_text_api_key_here
IBM_STT_URL=https://api.us-south.speech-to-text.watson.cloud.ibm.com

# IBM Watson Text-to-Speech configuration
IBM_TTS_API_KEY=your_ibm_text_to_speech_api_key_here
IBM_TTS_URL=https://api.us-south.text-to-speech.watson.cloud.ibm.com

# IBM Watson Assistant configuration (optional)
IBM_NLP_API_KEY=your_ibm_nlp_api_key_here
IBM_NLP_URL=https://api.us-south.assistant.watson.cloud.ibm.com
IBM_ASSISTANT_ID=your_assistant_id_here

# Server Configuration
FLASK_PORT=8000
FLASK_HOST=0.0.0.0
```

### 2. Install Dependencies
All dependencies are already installed. Key packages:
- `Flask` - Web framework
- `Flask-CORS` - Cross-Origin Resource Sharing
- `OpenAI` - OpenAI API client
- `requests` - HTTP library
- `python-dotenv` - Environment variable management

### 3. Project Structure
```
chatapp-with-voice-and-openai-outline/
├── server.py              # Flask backend with API routes
├── worker.py              # AI processing functions
├── .env                   # Configuration (API keys)
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Main web interface
├── static/
│   ├── style.css          # Styling
│   └── script.js          # Frontend logic
└── models/                # Model storage (if needed)
```

### 4. Running the Application

#### Option A: Local Development
```powershell
cd "c:\Users\Fezek\OneDrive\Desktop\AI_AGent\chatapp-with-voice-and-openai-outline"
python server.py
```

The application will be available at: `http://localhost:8000`

#### Option B: Using Docker
```powershell
docker build -t voice-assistant .
docker run -p 8000:8000 --env-file .env voice-assistant
```

## API Endpoints

### 1. `/` (GET)
Returns the main HTML interface

### 2. `/speech-to-text` (POST)
- **Input**: Audio blob (recorded speech)
- **Output**: JSON with transcribed text
```json
{
  "text": "What is the weather?"
}
```

### 3. `/process-message` (POST)
- **Input**: User message and voice preference
```json
{
  "userMessage": "Hello, how are you?",
  "voice": "nova"
}
```
- **Output**: AI response with audio
```json
{
  "openaiResponseText": "I'm doing great, thank you for asking!",
  "openaiResponseSpeech": "base64_encoded_audio_data"
}
```

## Available Voices for TTS
- `alloy` - Neutral voice
- `echo` - Deep voice
- `fable` - Storytelling voice
- `onyx` - Deep, smooth voice
- `nova` (default) - Bright, clear voice
- `shimmer` - High-pitched voice

## Features

### Frontend Features
- ✅ Voice recording with microphone
- ✅ Text input option
- ✅ Real-time chat interface
- ✅ Light/dark mode toggle
- ✅ Voice selection dropdown
- ✅ Play/repeat audio responses
- ✅ Loading animations
- ✅ Responsive design (Bootstrap)

### Backend Features
- ✅ Speech-to-text conversion (Whisper API)
- ✅ Natural language processing (GPT-4)
- ✅ Text-to-speech conversion (TTS API)
- ✅ CORS enabled for cross-origin requests
- ✅ Error handling and logging
- ✅ Base64 audio encoding for transmission

## Troubleshooting

### Issue: "No module named 'openai'"
**Solution**: Run `pip install -r requirements.txt`

### Issue: "OPENAI_API_KEY not found"
**Solution**: Ensure `.env` file exists in the project root and contains a valid API key

### Issue: Microphone not working
**Solution**: 
- Check browser permissions for microphone access
- Use HTTPS in production
- Ensure microphone is connected and enabled

### Issue: Audio not playing in frontend
**Solution**:
- Check browser console for JavaScript errors
- Verify CORS is enabled (Flask-CORS is configured)
- Try a different browser

### Issue: Connection refused on port 8000
**Solution**:
- Check if Flask server is running
- Try a different port: Edit `server.py` or `.env`
- Check firewall settings

## API Key Setup Instructions

### OpenAI API Key
1. Go to https://platform.openai.com/
2. Sign up or log in to your account
3. Navigate to API keys section
4. Create a new API key
5. Copy and paste it in the `.env` file

## Cost Considerations
- Whisper API: ~$0.02 per minute of audio
- GPT-4 API: Variable based on tokens used (~$0.03-0.06 per 1K tokens)
- TTS API: $15 per 1 million characters

## Security Best Practices
1. Never commit `.env` file to version control
2. Keep API keys confidential
3. Use environment variables for sensitive data
4. Implement rate limiting in production
5. Add authentication if deployed publicly

## Next Steps
1. Add your OpenAI API key to `.env`
2. Run `python server.py`
3. Open browser to `http://localhost:8000`
4. Test with voice or text input

## Support & Documentation
- OpenAI API Docs: https://platform.openai.com/docs/
- Flask Documentation: https://flask.palletsprojects.com/
- Whisper API: https://platform.openai.com/docs/guides/speech-to-text
- TTS API: https://platform.openai.com/docs/guides/text-to-speech
