from flask import Flask, render_template, request, jsonify
from scrapers import delhivery, bluedart, fedex
import os

app = Flask(__name__, template_folder='templates', static_folder='static')

SCRAPERS = {
    "delhivery": delhivery.track,
    "bluedart": bluedart.track,
    "fedex": fedex.track,
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/track', methods=['POST'])
def track():
    data = request.json or {}
    courier = data.get('courier')
    awb = data.get('awb')
    if not courier or not awb:
        return jsonify({"error": "courier and awb are required"}), 400
    courier = courier.lower()
    if courier not in SCRAPERS:
        return jsonify({"error": "unsupported courier", "supported": list(SCRAPERS.keys())}), 400
    try:
        result = SCRAPERS[courier](awb)
        return jsonify({"courier": courier, "awb": awb, "result": result})
    except Exception as e:
        return jsonify({"error": "scrape_failed", "message": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
