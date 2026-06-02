# 🎙️ Voice Assistant with OpenAI & Watson

A sophisticated, real-time voice-enabled AI assistant that combines cutting-edge language processing with intuitive voice interaction. Powered by OpenAI's GPT-4, Whisper, and TTS APIs, with a responsive web interface.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-3.1.1-green.svg)](https://flask.palletsprojects.com/)
[![OpenAI](https://img.shields.io/badge/openai-1.30.1-orange.svg)](https://openai.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## 📋 Table of Contents

- [Features](#-features)
- [Quick Start](#-quick-start)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Documentation](#-api-documentation)
- [Available Voices](#-available-voices)
- [Troubleshooting](#-troubleshooting)
- [Performance & Costs](#-performance--costs)
- [Security Best Practices](#-security-best-practices)
- [Advanced Configuration](#-advanced-configuration)
- [Contributing](#-contributing)
- [License](#-license)
- [Support](#-support)

---

## ✨ Features

### 🎤 Voice Interaction
- **Real-time Speech Recognition**: Convert spoken language to text using OpenAI's Whisper API
- **Natural Speech Synthesis**: Generate human-like audio responses with 6 distinct voice options
- **Audio Playback**: Built-in controls to play, replay, and manage audio responses
- **One-Click Recording**: Intuitive microphone button for seamless voice input

### 🧠 Intelligent Processing
- **GPT-4 Integration**: Advanced natural language understanding and generation
- **Context-Aware Responses**: Intelligent system prompts for consistent assistant behavior
- **Fast Processing**: Optimized API calls with minimal latency
- **Error Handling**: Graceful error management with informative feedback

### 🎨 User Interface
- **Responsive Design**: Mobile-friendly interface using Bootstrap 4
- **Dark/Light Mode**: Toggle between themes for comfortable viewing
- **Real-time Chat**: Interactive message display with timestamps
- **Loading Indicators**: Visual feedback during processing
- **Voice Selection**: Choose from 6 different voice personalities
- **Text Input Alternative**: Full support for keyboard input alongside voice

### ⚙️ Backend Infrastructure
- **RESTful API**: Clean, well-documented API endpoints
- **CORS Enabled**: Cross-origin resource sharing for flexibility
- **Async Processing**: Efficient handling of concurrent requests
- **Environment Configuration**: Secure API key management with .env files

---

## 🚀 Quick Start

### For Impatient Developers (30 seconds)

```bash
# Clone and navigate
cd chatapp-with-voice-and-openai-outline

# Add your OpenAI API key to .env
# OPENAI_API_KEY=sk-... (get from https://platform.openai.com/api-keys)

# Run
python server.py

# Visit: http://localhost:8000
```

---

## 📦 Prerequisites

Before you begin, ensure you have the following:

- **Python 3.8 or higher** - [Download](https://www.python.org/downloads/)
- **OpenAI API Key** - [Get one](https://platform.openai.com/api-keys) (Free trial available)
- **Git** - For cloning the repository
- **Modern Web Browser** - Chrome, Firefox, Safari, or Edge with microphone support
- **Internet Connection** - For API calls
- **Microphone** - For voice input (optional if using text input only)

### System Requirements
- **RAM**: Minimum 2GB (4GB recommended)
- **Storage**: ~500MB for dependencies
- **OS**: Windows, macOS, or Linux

---

## 📥 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/ibm-developer-skills-network/bkrva-chatapp-with-voice-and-openai-outline.git
cd chatapp-with-voice-and-openai-outline
```

### Step 2: Create Python Virtual Environment (Optional but Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies include:**
- `Flask` (3.1.1) - Web framework
- `Flask-CORS` (6.0.2) - Cross-Origin Resource Sharing
- `openai` (1.30.1+) - OpenAI API client
- `requests` - HTTP library for external APIs
- `python-dotenv` - Environment variable management

### Step 4: Verify Installation

```bash
python -c "import flask, openai; print('✓ Dependencies installed successfully')"
```

---

## ⚙️ Configuration

### Step 1: Set Up Environment Variables

Create or edit the `.env` file in the project root:

```bash
# Create .env file
touch .env  # macOS/Linux
# or
New-Item -Name ".env" -Type File  # Windows PowerShell
```

### Step 2: Add Your API Keys

```env
# ============================================
# OPENAI CONFIGURATION (Required)
# ============================================
# Get your API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-your_actual_key_here_not_this_text

# ============================================
# IBM WATSON CONFIGURATION
# ============================================
IBM_STT_API_KEY=your_ibm_speech_to_text_api_key_here
IBM_STT_URL=https://api.us-south.speech-to-text.watson.cloud.ibm.com
IBM_TTS_API_KEY=your_ibm_text_to_speech_api_key_here
IBM_TTS_URL=https://api.us-south.text-to-speech.watson.cloud.ibm.com
IBM_NLP_API_KEY=your_ibm_nlp_api_key_here
IBM_NLP_URL=https://api.us-south.assistant.watson.cloud.ibm.com
IBM_ASSISTANT_ID=your_assistant_id_here

# Use this value to switch between providers:
# AI_PROVIDER=openai  # default
# AI_PROVIDER=ibm
AI_PROVIDER=openai

# ============================================
# SERVER CONFIGURATION
# ============================================
# Server port (default: 8000)
FLASK_PORT=8000

# Server host (default: 0.0.0.0 - accessible from network)
# Use 127.0.0.1 for localhost only
FLASK_HOST=0.0.0.0

# Optional: Debug mode (default: True in development)
# Set to False in production
FLASK_DEBUG=True
```

### Step 3: Verify Configuration

```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(f'API Key loaded: {bool(os.getenv(\"OPENAI_API_KEY\"))}')"
```

---

## 🎯 Usage

### Starting the Application

```bash
# Ensure you're in the project directory
cd chatapp-with-voice-and-openai-outline

# Activate virtual environment (if created)
# venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Run the Flask server
python server.py
```

**Expected Output:**
```
 * Serving Flask app 'server'
 * Debug mode: on
 * Running on http://0.0.0.0:8000
 * Press CTRL+C to quit
```

### Accessing the Application

1. Open your web browser
2. Navigate to: `http://localhost:8000`
3. Grant microphone permissions when prompted
4. Start interacting!

### How to Use

#### 🎤 Voice Input Method
1. Click the **microphone icon**
2. Speak your question or command clearly
3. Click the icon again to stop recording
4. Wait for the AI response (text and audio)

#### ⌨️ Text Input Method
1. Type your question in the **input field**
2. Press **Enter** or click **Send**
3. Wait for the AI response

#### 🔊 Voice Selection
1. Use the **"Choose a Voice"** dropdown
2. Available options: Alloy, Echo, Fable, Onyx, Nova (default), Shimmer
3. Selection applies to all future responses

#### 🌓 Dark/Light Mode
1. Click the **toggle switch** in the top toolbar
2. Theme preference is maintained during session

#### 🔁 Replay Responses
- Click the **speaker icon** next to any bot response to replay it
- Click the **speaker icon** next to user messages to replay recorded input

---

## 📁 Project Structure

```
chatapp-with-voice-and-openai-outline/
│
├── 📄 README.md                    # Project documentation (you are here)
├── 📄 SETUP_GUIDE.md               # Detailed setup instructions
├── 📄 LICENSE                      # MIT License
├── 📄 Dockerfile                   # Docker containerization
│
├── 📄 server.py                    # Flask backend server
│   ├── Routes:
│   │   ├── GET  /                  # Serve main interface
│   │   ├── POST /speech-to-text    # Convert audio to text
│   │   └── POST /process-message   # Process message & generate response
│   └── Features:
│       ├── CORS enabled
│       ├── Error handling
│       └── JSON responses
│
├── 📄 worker.py                    # AI processing module
│   ├── speech_to_text()            # Whisper API integration
│   ├── text_to_speech()            # TTS API integration
│   └── openai_process_message()    # GPT-4 integration
│
├── 📄 requirements.txt             # Python dependencies
├── 📄 .env                         # Environment variables (API keys)
├── 📄 .gitignore                   # Git ignore rules
│
├── 📂 templates/                   # HTML templates
│   └── 📄 index.html              # Main web interface
│       ├── Header section
│       ├── Controls (voice, theme)
│       ├── Chat display area
│       ├── Input controls
│       └── Bootstrap 4 integration
│
├── 📂 static/                      # Static assets
│   ├── 📄 style.css               # Styling
│   │   ├── Light/dark mode themes
│   │   ├── Responsive design
│   │   ├── Chat styling
│   │   └── Control styling
│   │
│   └── 📄 script.js               # Frontend logic
│       ├── Audio recording
│       ├── API communication
│       ├── DOM manipulation
│       ├── Event handling
│       └── UI state management
│
└── 📂 models/                      # Model storage (optional)
    └── (for future model files)
```

---

## 🔌 API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### 1. **GET** `/`
Serves the main HTML interface.

**Response:**
- `200 OK` - Returns index.html
- Content-Type: `text/html`

**Example:**
```bash
curl http://localhost:8000
```

---

#### 2. **POST** `/speech-to-text`
Converts audio blob (WAV/MP3) to text using Whisper API.

**Request:**
- Method: `POST`
- Content-Type: `audio/wav` or `audio/mpeg`
- Body: Audio binary data

**Response:**
```json
{
  "text": "What is the weather today?"
}
```

**Status Codes:**
- `200 OK` - Successfully transcribed
- `400 Bad Request` - No audio data provided
- `500 Internal Server Error` - Transcription failed

**Example (using curl):**
```bash
curl -X POST http://localhost:8000/speech-to-text \
  --data-binary @audio.wav \
  -H "Content-Type: audio/wav"
```

**Frontend Example (JavaScript):**
```javascript
const audioBlob = new Blob(audioChunks, { type: "audio/mpeg" });
const response = await fetch('/speech-to-text', {
  method: "POST",
  body: audioBlob,
});
const data = await response.json();
console.log(data.text);
```

---

#### 3. **POST** `/process-message`
Processes user message through GPT-4 and generates speech response.

**Request:**
- Method: `POST`
- Content-Type: `application/json`
- Body:
```json
{
  "userMessage": "What is artificial intelligence?",
  "voice": "nova"
}
```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `userMessage` | string | Yes | The user's message to process |
| `voice` | string | No | Voice for TTS (default: "nova") |

**Response:**
```json
{
  "openaiResponseText": "Artificial intelligence (AI) is the simulation of human intelligence...",
  "openaiResponseSpeech": "SUQzBAAAI1ITlYy4qKmpqampqampqampqampqampqampqampqampqampqampqampqampqampqampq..."
}
```

**Notes:**
- `openaiResponseSpeech` is base64-encoded MP3 audio
- Maximum response length: ~500 tokens
- Uses system prompt for consistent behavior

**Status Codes:**
- `200 OK` - Successfully processed
- `400 Bad Request` - Missing userMessage
- `500 Internal Server Error` - Processing failed

**Example (JavaScript):**
```javascript
const response = await fetch('/process-message', {
  method: "POST",
  headers: {
    "Accept": "application/json",
    "Content-Type": "application/json"
  },
  body: JSON.stringify({
    userMessage: "Hello, how are you?",
    voice: "echo"
  })
});
const data = await response.json();
console.log(data.openaiResponseText);

// Play audio response
const audioData = atob(data.openaiResponseSpeech);
const audioBlob = new Blob([audioData], { type: "audio/mp3" });
const audioUrl = URL.createObjectURL(audioBlob);
const audio = new Audio(audioUrl);
audio.play();
```

---

## 🎙️ Available Voices

OpenAI TTS supports 6 distinct voices. Each has unique characteristics:

| Voice | Characteristics | Best For |
|-------|-----------------|----------|
| **alloy** | Neutral, balanced tone | General purpose, news |
| **echo** | Deep, resonant voice | Authoritative content |
| **fable** | Warm, storytelling voice | Narrative, creative |
| **onyx** | Deep, smooth, professional | Business, formal |
| **nova** | Bright, clear, energetic | Friendly, assistants |
| **shimmer** | High-pitched, cheerful | Friendly, upbeat |

### How to Change Voice

**In Frontend (UI):**
1. Click "Choose a Voice" dropdown
2. Select desired voice
3. All future responses will use selected voice

**In API Call:**
```javascript
await fetch('/process-message', {
  method: "POST",
  body: JSON.stringify({
    userMessage: "Hello!",
    voice: "echo"  // Change this
  })
});
```

**Testing Different Voices:**
```bash
# Test with different voices
curl -X POST http://localhost:8000/process-message \
  -H "Content-Type: application/json" \
  -d '{"userMessage": "Hello", "voice": "echo"}'

curl -X POST http://localhost:8000/process-message \
  -H "Content-Type: application/json" \
  -d '{"userMessage": "Hello", "voice": "onyx"}'
```

---

## 🔧 Troubleshooting

### Common Issues & Solutions

#### ❌ "ModuleNotFoundError: No module named 'openai'"

**Cause:** Dependencies not installed

**Solution:**
```bash
pip install -r requirements.txt
```

---

#### ❌ "OPENAI_API_KEY not found"

**Cause:** Missing or empty .env file

**Solutions:**
1. Ensure `.env` file exists in project root
2. Verify API key is set: `OPENAI_API_KEY=sk-...`
3. Restart Flask server after editing .env
4. Check for typos in variable name

**Debugging:**
```bash
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('OPENAI_API_KEY'))"
```

---

#### ❌ "Connection refused: 127.0.0.1:8000"

**Cause:** Flask server not running or different port

**Solutions:**
1. Start Flask server: `python server.py`
2. Check if running on different port in .env
3. Check for port conflicts: `netstat -an | grep 8000` (Windows)
4. Try different port: Edit `.env` and set `FLASK_PORT=8001`

---

#### ❌ "Microphone not working / Permission denied"

**Cause:** Browser permissions not granted or microphone issues

**Solutions:**
1. **Check Browser Permissions:**
   - Chrome: Settings → Privacy → Microphone
   - Firefox: Preferences → Privacy → Microphone
   - Safari: System Preferences → Security & Privacy → Microphone

2. **Grant Permission:**
   - Refresh page: `F5` or `Ctrl+R`
   - Click "Allow" when prompted
   - Check if microphone appears in browser settings

3. **Check Hardware:**
   - Test microphone in OS settings
   - Try different browser
   - Check browser console for JavaScript errors: `F12`

4. **HTTPS Requirement:**
   - Localhost works without HTTPS
   - Production deployment requires HTTPS
   - Use Let's Encrypt for free SSL certificates

---

#### ❌ "Audio not playing / Silent response"

**Cause:** Audio encoding/playback issues

**Solutions:**
1. Check browser console for errors: `F12` → Console tab
2. Verify volume is not muted
3. Test system audio: Play YouTube video
4. Try different browser
5. Check OpenAI API status: https://status.openai.com/
6. Verify TTS is working:
   ```bash
   curl -X POST http://localhost:8000/process-message \
     -H "Content-Type: application/json" \
     -d '{"userMessage": "Test audio", "voice": "nova"}'
   ```

---

#### ❌ "API Error: Invalid API Key"

**Cause:** Incorrect or expired OpenAI API key

**Solutions:**
1. Verify API key at: https://platform.openai.com/api-keys
2. Check for extra spaces or characters in .env
3. Regenerate key if necessary
4. Check API key quota/limits: https://platform.openai.com/account/billing/overview
5. Restart Flask after updating key

---

#### ❌ "Rate limit exceeded"

**Cause:** Too many API requests in short time

**Solutions:**
1. Wait a few minutes before retrying
2. Check OpenAI usage: https://platform.openai.com/account/usage/overview
3. Upgrade plan for higher rate limits
4. Implement request throttling in frontend

---

#### ❌ "CORS error: Access to fetch blocked"

**Cause:** Cross-origin request blocked (should not occur as CORS is enabled)

**Solutions:**
1. Verify CORS is enabled in server.py (should be)
2. Check browser console: `F12` → Console tab
3. Restart Flask server
4. Clear browser cache: `Ctrl+Shift+Delete`
5. Try incognito/private mode

---

#### ❌ "Request timeout"

**Cause:** Slow network or long processing time

**Solutions:**
1. Check internet connection
2. Try shorter messages
3. Check OpenAI API status
4. Increase timeout in script.js if needed
5. Check system resources (CPU, RAM)

---

#### ❌ "Text is garbled / Wrong language"

**Cause:** Audio quality or language detection issue

**Solutions:**
1. Speak more clearly
2. Reduce background noise
3. Use microphone closer to mouth
4. Try simpler words/phrases
5. Record in quiet environment

---

### Debug Mode

Enable debug logging:

```python
# In server.py, modify the last line:
if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.DEBUG)
    app.run(debug=True)
```

Then check terminal output for detailed error information.

---

## 💰 Performance & Costs

### API Pricing (as of June 2024)

| Service | Pricing | Details |
|---------|---------|---------|
| **Whisper** (Speech-to-Text) | $0.02 / min | Billed per minute of audio |
| **GPT-4** | $0.03-0.06 / 1K tokens | Input/output tokens vary |
| **TTS** | $15 / 1M characters | Input characters only |

### Cost Estimation

**Typical Usage Pattern:**
- 1 minute audio = $0.02 (Whisper)
- 100 token response = $0.003 (GPT-4)
- 300 character response = $0.0045 (TTS)
- **Total per interaction: ~$0.03**

**Monthly Estimates:**
- 100 interactions/day = ~$90/month
- 10 interactions/day = ~$9/month
- Minimal usage (1 interaction/day) = ~$0.90/month

### Cost Optimization Tips

1. **Reduce audio length:** Write longer messages instead of speaking short phrases
2. **Use GPT-3.5-turbo:** Cheaper than GPT-4 (requires code modification)
3. **Batch similar requests:** Process multiple items at once
4. **Cache responses:** Store common answers
5. **Set token limits:** Limit max_tokens in API calls
6. **Monitor usage:** Track at https://platform.openai.com/account/usage

### Free Credits

OpenAI provides:
- **$5 free trial credits** for new accounts
- **3 months validity** from account creation
- Use for testing and development

---

## 🔐 Security Best Practices

### 1. API Key Protection

**❌ DON'T:**
```bash
# Don't commit .env to git
# Don't hardcode keys in source files
# Don't share keys in emails/chat
# Don't post keys in GitHub issues
```

**✅ DO:**
```bash
# Add to .gitignore:
echo ".env" >> .gitignore
echo "*.env" >> .gitignore
echo "venv/" >> .gitignore

# Use environment variables
# Rotate keys regularly
# Use different keys for dev/prod
```

### 2. .gitignore Setup

```bash
# Sensitive files
.env
.env.local
.env.*.local
*.key
*.pem

# Dependencies
venv/
__pycache__/
*.pyc

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Logs
*.log
```

### 3. Environment-Specific Configuration

**Development (.env.dev):**
```env
OPENAI_API_KEY=sk-test-key
FLASK_DEBUG=True
FLASK_HOST=127.0.0.1
```

**Production (.env.prod):**
```env
OPENAI_API_KEY=sk-prod-key
FLASK_DEBUG=False
FLASK_HOST=0.0.0.0
```

### 4. HTTPS in Production

```bash
# Using Flask-Talisman for security headers
pip install flask-talisman

# Or use nginx/Apache reverse proxy
# Or use Gunicorn + Let's Encrypt
```

### 5. Input Validation

The application includes:
- HTML sanitization
- XSS prevention
- Input length limits
- Error message sanitization

### 6. Rate Limiting

For production, add rate limiting:

```bash
pip install flask-limiter
```

### 7. Authentication (if needed)

```bash
pip install flask-login
pip install python-jose[cryptography]
```

---

## ⚙️ Advanced Configuration

### Custom System Prompt

Modify the assistant's behavior by editing worker.py:

```python
def openai_process_message(user_message):
    response = openai_client.chat.completions.create(
        model="gpt-4",
        messages=[
            {
                "role": "system",
                "content": "YOUR CUSTOM PROMPT HERE"  # Edit this
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )
    return response.choices[0].message.content
```

**Example Prompts:**

```python
# Professional Assistant
"You are a professional business consultant..."

# Humorous Assistant
"You are a funny, witty AI assistant who loves jokes..."

# Technical Expert
"You are an expert software engineer and system architect..."

# Language Tutor
"You are an English language tutor helping non-native speakers..."
```

### Use Different AI Model

```python
model="gpt-3.5-turbo"  # Faster, cheaper
model="gpt-4-turbo"    # More capable
model="gpt-4"          # Most advanced
```

### Adjust Response Parameters

```python
temperature=0.7,        # 0-2, higher = more creative
max_tokens=500,         # Maximum response length
top_p=1,               # Nucleus sampling
presence_penalty=0,    # Discourage repetition
frequency_penalty=0    # Reduce frequency of topics
```

### Enable Voice Logging

```python
# In worker.py
import logging

logging.basicConfig(
    filename='voice_assistant.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

---

## 🐳 Docker Deployment

### Build Docker Image

```bash
docker build -t voice-assistant .
```

### Run Docker Container

```bash
# With environment variables
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=sk-... \
  voice-assistant

# With .env file
docker run -p 8000:8000 \
  --env-file .env \
  voice-assistant

# With volume mounting for logs
docker run -p 8000:8000 \
  --env-file .env \
  -v $(pwd)/logs:/app/logs \
  voice-assistant
```

### Docker Compose (Multi-container)

```yaml
version: '3.8'
services:
  voice-assistant:
    build: .
    ports:
      - "8000:8000"
    env_file:
      - .env
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
```

Run with: `docker-compose up`

---

## 📊 Testing

### Manual Testing

```bash
# Test speech-to-text
curl -X POST http://localhost:8000/speech-to-text \
  --data-binary @test_audio.wav

# Test message processing
curl -X POST http://localhost:8000/process-message \
  -H "Content-Type: application/json" \
  -d '{"userMessage": "Hello", "voice": "nova"}'
```

### Automated Testing

Create `test_app.py`:

```python
import unittest
from server import app

class TestVoiceAssistant(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
    
    def test_index_route(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_process_message(self):
        response = self.client.post('/process-message',
            json={"userMessage": "Hello", "voice": "nova"}
        )
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
```

Run with: `python -m unittest test_app.py`

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

### Getting Started
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Test thoroughly
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable names
- Add docstrings to functions
- Include error handling
- Write comments for complex logic

### Testing
- Test all new features
- Ensure no breaking changes
- Test edge cases
- Document test procedures

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**MIT License Summary:**
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ⚠️ Include license
- ⚠️ No liability

---

## 📞 Support

### Getting Help

- **Documentation**: Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup
- **Issues**: Search existing [GitHub Issues](../../issues)
- **Q&A**: Check the Troubleshooting section above
- **OpenAI Docs**: https://platform.openai.com/docs/

### Reporting Bugs

1. Check if bug already exists
2. Provide clear description
3. Include error message/logs
4. Provide steps to reproduce
5. Include environment details (OS, Python version, etc.)

### Feature Requests

1. Check if feature already requested
2. Explain use case
3. Provide examples/mockups
4. Include any relevant links/resources

---

## 🙏 Acknowledgments

- **OpenAI** - GPT-4, Whisper, and TTS APIs
- **IBM** - Watson Speech-to-Text, Text-to-Speech, and Assistant APIs
- **Flask** - Web framework
- **Bootstrap** - UI framework

---

## 📈 Roadmap

### Planned Features
- [x] IBM Watson integration option
- [ ] Multi-language support
- [ ] User conversation history
- [ ] Sentiment analysis
- [ ] Response customization profiles
- [ ] Mobile app (React Native)
- [ ] Real-time transcription display
- [ ] Context memory (multi-turn conversations)

### Future Improvements
- [ ] Docker Compose setup
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User authentication
- [ ] Admin dashboard
- [ ] Analytics and metrics
- [ ] API rate limiting
- [ ] Advanced caching

---

## 📝 Version History

### v1.0.0 (June 2024)
- Initial release
- Speech-to-text integration
- Text-to-speech support
- GPT-4 integration
- Web UI with dark mode
- Voice selection options

---

## ⭐ Show Your Support

If this project helped you, please:
- ⭐ Star this repository
- 🐛 Report bugs
- 💡 Suggest features
- 📣 Share with others
- 🤝 Contribute

---

## 📧 Contact

For questions or feedback:
- Open an issue on GitHub
- Check existing discussions
- Review documentation

---

## ⚖️ Disclaimer

This project is provided "as-is" without warranty. Users are responsible for:
- Complying with OpenAI's Terms of Service
- Protecting API keys
- Managing API costs
- Monitoring API usage
- Respecting rate limits

**Use responsibly and ethically.**

---

**Last Updated:** June 2, 2026  
**Version:** 1.0.0  
**Maintainer:** [Your Name/Organization]

---

Made with ❤️ for AI enthusiasts