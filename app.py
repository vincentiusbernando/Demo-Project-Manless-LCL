import os
from agent.state import create_session
from flask import (
    Flask,
    render_template,
    request,
    jsonify
)

from speech.stt import transcribe
from speech.tts import text_to_speech

from agent.state import create_session
from agent.extractor import extract_information
from agent.manager import handle

app = Flask(__name__)

SESSION = create_session()


@app.route("/")
def home():
    return render_template(
        "index.html"
    )

@app.route("/session")
def get_session():

    return jsonify(
        SESSION
    )

@app.route(
    "/reset",
    methods=["POST"]
)
def reset():

    global SESSION

    SESSION = create_session()

    return jsonify({
        "success": True
    })

@app.route("/voice", methods=["POST"])
def voice():

    global SESSION

    file = request.files["audio"]

    path = "uploads/audio.webm"

    file.save(path)

    user_text = transcribe(path)

    extracted = extract_information(
        user_text
    )

    for k, v in extracted.items():

        if (
            v is not None
            and k in SESSION
        ):
            SESSION[k] = v

    result = handle(
        SESSION
    )

    audio_path = "static/reply.mp3"

    text_to_speech(
        result["response"],
        audio_path
    )

    return jsonify({
        "user_text": user_text,
        "session": SESSION,
        "response": result["response"],
        "audio": "/static/reply.mp3",
        "extracted": extracted
    })


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )