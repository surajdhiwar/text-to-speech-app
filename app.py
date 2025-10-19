from flask import Flask, request, send_file, jsonify
import requests
import tempfile

app = Flask(__name__)

# This route handles text-to-speech requests
@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    text = data.get('text', '').strip()
    if not text:
        return jsonify({'error': 'Please enter some text'}), 400

    # Send the text to the OpenTTS service (running locally)
    opentts_url = 'http://localhost:5500/api/tts'
    params = {
        'voice': 'espeak:hi',  # You can change to 'espeak:en' or 'espeak:hi'
        'text': text
    }

    # Call OpenTTS service
    response = requests.get(opentts_url, params=params)
    if response.status_code != 200:
        return jsonify({'error': 'Failed to get audio from OpenTTS'}), 500

    # Save audio to temporary file
    temp_audio = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
    temp_audio.write(response.content)
    temp_audio.flush()

    return send_file(temp_audio.name, mimetype='audio/wav')

# Serve HTML file
@app.route('/')
def home():
    return open('index.html', encoding='utf-8').read()


if __name__ == '__main__':
    app.run(debug=True, port=5000)
