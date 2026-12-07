// Самостоятельное задание 2: think time sleep(1) вместо sleep(0.2)
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 1,
  duration: '10s',
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300'],
    checks: ['rate>0.99'],
  },
};

export default function () {
  const health = http.get('http://127.0.0.1:8001/health');
  check(health, { 'health 200': r => r.status === 200 });

  const res = http.get(
    'http://127.0.0.1:8001/api/price?amount=5000&zone=city'
  );
  check(res, {
    'price 200': r => r.status === 200,
    'total 6000': r => r.status === 200 && r.json('total') === 6000,
  });

  sleep(1);
}
