import pytest
import requests

BASE = 'http://127.0.0.1:8003'


def get_delivery(params):
    return requests.get(BASE + '/delivery', params=params, timeout=5)


def test_health():
    r = requests.get(BASE + '/health', timeout=5)
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


# Исходные три случая; задание 4: дополнительно проверяется delivery_type
@pytest.mark.parametrize('amount,zone,fee,total,delivery_type', [
    (0, 'city', 1000, 1000, 'paid'),
    (9999, 'region', 2000, 11999, 'paid'),
    (10000, 'region', 0, 10000, 'free'),
])
def test_delivery(amount, zone, fee, total, delivery_type):
    r = get_delivery({'amount': amount, 'zone': zone})
    assert r.status_code == 200
    assert r.json() == {'fee': fee, 'total': total, 'delivery_type': delivery_type}


def test_bad_amount():
    r = get_delivery({'amount': '-1', 'zone': 'city'})
    assert r.status_code == 400


# Задание 1: отсутствуют обязательные параметры
def test_missing_zone():
    r = get_delivery({'amount': 5000})
    assert r.status_code == 400


def test_missing_amount():
    r = get_delivery({'zone': 'city'})
    assert r.status_code == 400


# Задание 2: граница бесплатной доставки 9999 / 10000 / 10001
@pytest.mark.parametrize('amount,zone,fee', [
    (9999, 'city', 1000),
    (10000, 'city', 0),
    (10001, 'city', 0),
    (9999, 'region', 2000),
    (10000, 'region', 0),
    (10001, 'region', 0),
])
def test_free_delivery_boundary(amount, zone, fee):
    r = get_delivery({'amount': amount, 'zone': zone})
    assert r.status_code == 200
    data = r.json()
    assert data['fee'] == fee
    assert data['total'] == amount + fee


# Задание 3: самовывоз бесплатный при любой сумме
@pytest.mark.parametrize('amount', [500, 20000])
def test_pickup_is_free(amount):
    r = get_delivery({'amount': amount, 'zone': 'pickup'})
    assert r.status_code == 200
    assert r.json() == {'fee': 0, 'total': amount, 'delivery_type': 'free'}


# Задание 5: список зон
def test_zones():
    r = requests.get(BASE + '/zones', timeout=5)
    assert r.status_code == 200
    assert set(r.json()['zones']) == {'city', 'region', 'pickup'}


# Задание 6: отрицательные сценарии 404 и 405
def test_unknown_route():
    r = requests.get(BASE + '/unknown', timeout=5)
    assert r.status_code == 404


def test_post_not_allowed():
    r = requests.post(BASE + '/delivery', data={'amount': 5000, 'zone': 'city'}, timeout=5)
    assert r.status_code == 405


# Задание 7: один и тот же запрос три раза даёт одинаковый ответ
def test_same_request_is_stable():
    answers = [get_delivery({'amount': 5000, 'zone': 'city'}).json() for _ in range(3)]
    assert answers[0] == answers[1] == answers[2] == {'fee': 1000, 'total': 6000, 'delivery_type': 'paid'}
