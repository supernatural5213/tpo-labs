import pytest
import requests

BASE = 'http://127.0.0.1:8003'


def test_health():
    r = requests.get(BASE + '/health', timeout=5)
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


@pytest.mark.parametrize('amount,zone,fee,total', [
    (0, 'city', 1000, 1000),
    (9999, 'region', 2000, 11999),
    (10000, 'region', 0, 10000),
])
def test_delivery(amount, zone, fee, total):
    r = requests.get(BASE + '/delivery',
                     params={'amount': amount, 'zone': zone}, timeout=5)
    assert r.status_code == 200
    assert r.json() == {'fee': fee, 'total': total}


def test_bad_amount():
    r = requests.get(BASE + '/delivery',
                     params={'amount': '-1', 'zone': 'city'}, timeout=5)
    assert r.status_code == 400
