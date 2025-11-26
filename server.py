from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/reportar', methods=['POST'])
def reportar():
    datos = request.get_json()
    print(f"📡 Datos recibidos: {datos}")
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
