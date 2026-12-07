// Самостоятельные задания 1 и 3:
// третий запрос с граничной суммой 10000 (region) и дополнительный порог checks rate>0.999
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 1,
  duration: '10s',
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300'],
    checks: ['rate>0.99', 'rate>0.999'],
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

  const edge = http.get(
    'http://127.0.0.1:8001/api/price?amount=10000&zone=region'
  );
  check(edge, {
    'edge 200': r => r.status === 200,
    'edge total 10000': r => r.status === 200 && r.json('total') === 10000,
  });

  sleep(0.2);
}
