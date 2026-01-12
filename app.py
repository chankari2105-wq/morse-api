from flask import Flask, request, jsonify

app = Flask(__name__)

# Morse code dictionary
TEXT_TO_MORSE = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',
    'E': '.',     'F': '..-.',  'G': '--.',   'H': '....',
    'I': '..',    'J': '.---',  'K': '-.-',   'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',   'P': '.--.',
    'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',
    'Y': '-.--',  'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.'
}

MORSE_TO_TEXT = {v: k for k, v in TEXT_TO_MORSE.items()}


@app.route("/")
def home():
    return jsonify({"message": "Text ↔ Morse Code API is running"})


@app.route("/api/text-to-morse", methods=["POST"])
def text_to_morse():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "Text input missing"}), 400

    text = data["text"].upper()
    result = []

    for char in text:
        if char == " ":
            result.append("/")
        elif char in TEXT_TO_MORSE:
            result.append(TEXT_TO_MORSE[char])
        else:
            return jsonify({"error": "Unsupported character detected"}), 400

    return jsonify({
        "input": data["text"],
        "output": " ".join(result)
    })


@app.route("/api/morse-to-text", methods=["POST"])
def morse_to_text():
    data = request.get_json()

    if not data or "morse" not in data:
        return jsonify({"error": "Morse input missing"}), 400

    morse_words = data["morse"].split(" / ")
    result_words = []

    for word in morse_words:
        letters = word.split()
        decoded_word = ""

        for letter in letters:
            if letter in MORSE_TO_TEXT:
                decoded_word += MORSE_TO_TEXT[letter]
            else:
                return jsonify({"error": "Invalid Morse code detected"}), 400

        result_words.append(decoded_word)

    return jsonify({
        "input": data["morse"],
        "output": " ".join(result_words)
    })


if __name__ == "__main__":
    app.run(debug=True)
