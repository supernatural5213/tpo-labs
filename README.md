# Тестирование ПО: лабораторные работы

Учебное приложение Flask + SQLite с REST API пользователей:

| Метод | Путь | Назначение |
|---|---|---|
| GET | /api/users | список пользователей (limit, offset) |
| POST | /api/users | создание пользователя |
| DELETE | /api/users/<id> | удаление пользователя |

* ЛР4: нагрузочное тестирование (Locust), workflow `.github/workflows/load-test.yml`.
* ЛР5: SAST (Bandit), DAST (OWASP ZAP), негативные API-тесты, workflow `.github/workflows/security.yml`.

Локальный запуск:

```
pip install -r requirements.txt
python app.py
locust -f locustfile.py --headless -u 50 -r 10 --run-time 1m --host=http://127.0.0.1:5000 --csv=load_report
```

## ЛР10–ЛР13 (вторая часть курса)

| Папка | Работа | Workflow |
|---|---|---|
| `lab10_k6/` | ЛР10: нагрузочное тестирование HTTP-сервиса в k6 (1/5/10 VU, thresholds) | `.github/workflows/lab10-k6.yml` |
| `lab11_security/` | ЛР11: пассивная проверка OWASP ZAP (baseline) и аудит зависимостей pip-audit | `.github/workflows/lab11-security.yml` |
| `lab13_docker/` | ЛР13: API расчёта доставки на Flask, тесты pytest, образ и контейнер Docker | `.github/workflows/lab13-docker.yml` |

ЛР9 (GitHub Actions + Playwright) вынесена в отдельный репозиторий `lab9-playwright-ci`.
Журналы команд, скриншоты и отчёты каждого прогона сохраняются в ветку `ci-reports`.
