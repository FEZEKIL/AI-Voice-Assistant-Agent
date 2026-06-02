from openai import OpenAI
import requests
import os
from dotenv import load_dotenv
from ibm_watson import SpeechToTextV1, TextToSpeechV1, AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
import json

load_dotenv()

# ========================================
# Initialize AI Providers
# ========================================

# OpenAI Client
openai_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# IBM Watson Clients
try:
    # Speech-to-Text
    stt_authenticator = IAMAuthenticator(apikey=os.getenv('IBM_STT_API_KEY'))
    ibm_stt_client = SpeechToTextV1(authenticator=stt_authenticator)
    ibm_stt_client.set_service_url(os.getenv('IBM_STT_URL'))
    
    # Text-to-Speech
    tts_authenticator = IAMAuthenticator(apikey=os.getenv('IBM_TTS_API_KEY'))
    ibm_tts_client = TextToSpeechV1(authenticator=tts_authenticator)
    ibm_tts_client.set_service_url(os.getenv('IBM_TTS_URL'))
    
    # Assistant (for NLP)
    nlp_authenticator = IAMAuthenticator(apikey=os.getenv('IBM_NLP_API_KEY'))
    ibm_assistant_client = AssistantV2(version='2023-06-15', authenticator=nlp_authenticator)
    ibm_assistant_client.set_service_url(os.getenv('IBM_NLP_URL'))
    
    IBM_CONFIGURED = True
except Exception as e:
    print(f"Warning: IBM Watson not fully configured - {str(e)}")
    IBM_CONFIGURED = False

# Get provider preference
AI_PROVIDER = os.getenv('AI_PROVIDER', 'openai').lower()


# ========================================
# OPENAI IMPLEMENTATIONS
# ========================================

def openai_speech_to_text(audio_binary, content_type='audio/wav'):
    """
    Convert audio binary data to text using OpenAI's Whisper API
    """
    try:
        transcript = openai_client.audio.transcriptions.create(
            model="whisper-1",
            file=("audio_input", audio_binary, content_type)
        )
        return transcript.text
    except Exception as e:
        print(f"Error in openai_speech_to_text: {str(e)}")
        return None


def openai_text_to_speech(text, voice="nova"):
    """
    Convert text to speech using OpenAI's TTS API
    Supported voices: alloy, echo, fable, onyx, nova, shimmer
    """
    try:
        response = openai_client.audio.speech.create(
            model="tts-1",
            voice=voice if voice else "nova",
            input=text,
            response_format="mp3"
        )
        return response.content
    except Exception as e:
        print(f"Error in openai_text_to_speech: {str(e)}")
        return None


def openai_process_message(user_message):
    """
    Process user message using OpenAI's GPT API
    Returns the assistant's response text
    """
    try:
        response = openai_client.chat.completions.create(
            model="gpt-4",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful and friendly personal voice assistant. Provide concise and useful responses."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error in openai_process_message: {str(e)}")
        return None


# ========================================
# IBM WATSON IMPLEMENTATIONS
# ========================================

def ibm_speech_to_text(audio_binary, content_type='audio/wav'):
    """
    Convert audio binary data to text using IBM Watson Speech-to-Text API
    """
    if not IBM_CONFIGURED:
        print("Warning: IBM Watson not configured, falling back to OpenAI")
        return openai_speech_to_text(audio_binary, content_type)
    
    try:
        response = ibm_stt_client.recognize(
            audio=audio_binary,
            content_type=content_type,
            model='en-US_BroadbandModel',
            timestamps=False,
            word_confidence=False
        ).get_result()
        
        # Extract transcript
        if response.get('results'):
            transcript = response['results'][0]['alternatives'][0]['transcript']
            return transcript
        return None
    except Exception as e:
        print(f"Error in ibm_speech_to_text: {str(e)}")
        print("Falling back to OpenAI...")
        return openai_speech_to_text(audio_binary, content_type)


def ibm_text_to_speech(text, voice="en-US_AllisonV3Voice"):
    """
    Convert text to speech using IBM Watson Text-to-Speech API
    
    Available voices:
    - en-US_AllisonV3Voice (default, female)
    - en-US_emilyV3Voice (female)
    - en-US_henryV3Voice (male)
    - en-US_oliviaV3Voice (female)
    - en-US_michaelV3Voice (male)
    """
    if not IBM_CONFIGURED:
        print("Warning: IBM Watson not configured, falling back to OpenAI")
        return openai_text_to_speech(text)
    
    try:
        response = ibm_tts_client.synthesize(
            text=text,
            voice=voice if voice else "en-US_AllisonV3Voice",
            accept='audio/mp3'
        ).get_result()
        
        return response.content
    except Exception as e:
        print(f"Error in ibm_text_to_speech: {str(e)}")
        print("Falling back to OpenAI...")
        return openai_text_to_speech(text)



def ibm_process_message(user_message):
    """
    Process user message using IBM Watson Assistant
    Returns the assistant's response text
    """
    if not IBM_CONFIGURED:
        print("Warning: IBM Watson not configured, falling back to OpenAI")
        return openai_process_message(user_message)
    
    try:
        assistant_id = os.getenv('IBM_ASSISTANT_ID')
        
        # Create session
        session_response = ibm_assistant_client.create_session(
            assistant_id=assistant_id
        ).get_result()
        session_id = session_response['session_id']
        
        # Send message
        response = ibm_assistant_client.message(
            assistant_id=assistant_id,
            session_id=session_id,
            input={
                'message_type': 'text',
                'text': user_message
            }
        ).get_result()
        
        # Extract response
        if response['output']['generic']:
            return response['output']['generic'][0]['text']
        return None
    except Exception as e:
        print(f"Error in ibm_process_message: {str(e)}")
        print("Falling back to OpenAI...")
        return openai_process_message(user_message)


# ========================================
# PROVIDER-AGNOSTIC WRAPPERS (Public API)
# ========================================

def speech_to_text(audio_binary, content_type='audio/wav', provider=None):
    """
    Convert audio binary data to text
    Automatically uses configured provider (OpenAI or IBM Watson)
    """
    provider = (provider or AI_PROVIDER).lower()
    if provider == 'ibm':
        return ibm_speech_to_text(audio_binary, content_type=content_type)
    else:
        return openai_speech_to_text(audio_binary, content_type=content_type)


def text_to_speech(text, voice=None, provider=None):
    """
    Convert text to speech
    Automatically uses configured provider (OpenAI or IBM Watson)
    
    OpenAI voices: alloy, echo, fable, onyx, nova (default), shimmer
    IBM voices: en-US_AllisonV3Voice, en-US_emilyV3Voice, etc.
    """
    provider = (provider or AI_PROVIDER).lower()
    if voice is None:
        voice = "nova" if provider == 'openai' else "en-US_AllisonV3Voice"
    
    if provider == 'ibm':
        return ibm_text_to_speech(text, voice)
    else:
        if voice.startswith('en-'):
            voice = "nova"
        return openai_text_to_speech(text, voice)


def process_message(user_message, provider=None):
    """
    Process user message and generate AI response
    Automatically uses configured provider (OpenAI or IBM Watson)
    """
    provider = (provider or AI_PROVIDER).lower()
    if provider == 'ibm':
        return ibm_process_message(user_message)
    else:
        return openai_process_message(user_message)


# Keep backward compatibility
def openai_process_message_legacy(user_message):
    """Alias for backward compatibility"""
    return openai_process_message(user_message)
