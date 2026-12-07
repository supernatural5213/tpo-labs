from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get('/health')
def health():
    return jsonify(status='ok')


@app.get('/delivery')
def delivery():
    raw = request.args.get('amount', '')
    zone = request.args.get('zone', '')
    if not raw.isdecimal() or zone not in ('city', 'region'):
        return jsonify(error='bad input'), 400
    amount = int(raw)
    fee = 0 if amount >= 10000 else (1000 if zone == 'city' else 2000)
    return jsonify(fee=fee, total=amount + fee)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8003)
