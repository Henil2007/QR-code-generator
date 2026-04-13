from flask import Flask, request, send_file, jsonify
import qrcode
import io

app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/generate', methods=['POST'])
def generate_qr():
    data = request.get_json()
    text = data.get('text', '').strip()

    if not text:
        return jsonify({'error': 'No text or URL provided'}), 400

    img = qrcode.make(text)

    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)

    return send_file(buf, mimetype='image/png')

if __name__ == '__main__':
    print("Running at http://localhost:5000")
    app.run(debug=True, port=5000)