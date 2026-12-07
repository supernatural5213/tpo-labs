import logging

from flask import Flask, jsonify, request

app = Flask(__name__)
app.logger.setLevel(logging.INFO)  # задание 9: сообщения уровня INFO видны в терминале и docker logs

ZONES = ['city', 'region', 'pickup']  # задание 3: добавлен самовывоз


@app.get('/health')
def health():
    return jsonify(status='ok')


@app.get('/zones')  # задание 5: список допустимых зон
def zones():
    return jsonify(zones=ZONES)


@app.get('/delivery')
def delivery():
    raw = request.args.get('amount', '')
    zone = request.args.get('zone', '')
    app.logger.info('delivery request: amount=%s zone=%s', raw, zone)
    if not raw.isdecimal() or zone not in ZONES:
        return jsonify(error='bad input'), 400
    amount = int(raw)
    if zone == 'pickup' or amount >= 10000:
        fee = 0
    else:
        fee = 1000 if zone == 'city' else 2000
    delivery_type = 'free' if fee == 0 else 'paid'  # задание 4
    return jsonify(fee=fee, total=amount + fee, delivery_type=delivery_type)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8003)
