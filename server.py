import base64
import json
from flask import Flask, render_template, request, jsonify
from worker import speech_to_text, text_to_speech, process_message
from flask_cors import CORS
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
cors = CORS(app, resources={r"/*": {"origins": "*"}})


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/speech-to-text', methods=['POST'])
def speech_to_text_route():
    """
    Endpoint to convert speech (audio) to text
    Receives audio blob from frontend and returns transcribed text
    """
    try:
        # Get audio data from request
        audio_data = request.get_data()
        content_type = request.content_type or 'audio/wav'
        
        if not audio_data:
            return jsonify({"text": "", "error": "No audio data provided"}), 400
        
        # Convert audio to text using configured AI provider
        text_result = speech_to_text(audio_data, content_type=content_type)
        
        if text_result:
            return jsonify({"text": text_result}), 200
        else:
            return jsonify({"text": "", "error": "Failed to transcribe audio"}), 500
            
    except Exception as e:
        print(f"Error in speech_to_text_route: {str(e)}")
        return jsonify({"text": "", "error": str(e)}), 500


@app.route('/process-message', methods=['POST'])
def process_prompt_route():
    """
    Endpoint to process user message and generate AI response with speech
    Receives JSON with userMessage and voice preference
    Returns JSON with text response and audio speech
    """
    try:
        data = request.get_json()
        user_message = data.get('userMessage', '')
        voice_option = data.get('voice', 'nova')
        
        provider = data.get('provider', None)
        if not user_message:
            return jsonify({
                "openaiResponseText": "",
                "openaiResponseSpeech": None,
                "error": "No user message provided"
            }), 400
        
        response_text = process_message(user_message, provider=provider)
        
        if not response_text:
            return jsonify({
                "openaiResponseText": "",
                "openaiResponseSpeech": None,
                "error": "Failed to process message"
            }), 500
        
        # Convert response text to speech
        speech_audio = text_to_speech(response_text, voice_option, provider=provider)
        
        # Encode audio to base64 for transmission
        speech_base64 = None
        if speech_audio:
            speech_base64 = base64.b64encode(speech_audio).decode('utf-8')
        
        response = app.response_class(
            response=json.dumps({
                "openaiResponseText": response_text,
                "openaiResponseSpeech": speech_base64
            }),
            status=200,
            mimetype='application/json'
        )
        return response
        
    except Exception as e:
        print(f"Error in process_prompt_route: {str(e)}")
        return jsonify({
            "openaiResponseText": "",
            "openaiResponseSpeech": None,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    port = int(os.getenv('FLASK_PORT', 8000))
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    app.run(port=port, host=host, debug=True)
