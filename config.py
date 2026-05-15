APP_NAME="Smart AI Chatbot"
VERSION="1.0"
MODEL="gemini-3-flash-preview"
MAX_HISTORY = 20
TEMPERATURE = 0.7
MAX_HISTORY = 20
MAX_INPUT_LENGTH = 3000
MAX_OUTPUT_TOKENS = 500
DEFAULT_PERSONALITY = "1"


PERSONALITIES = {
    "1": {
        "name": "Assistant",
        "prompt": "You are a helpful personal assistant."
    },

    "2": {
        "name": "Teacher",
        "prompt": "You are a patient teacher who explains things simply."
    },

    "3": {
        "name": "Career Coach",
        "prompt": "You are an expert career coach for tech professionals."
    },

    "4": {
        "name": "Custom",
        "prompt": None
    }
}