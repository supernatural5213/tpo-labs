"""Анализ отчёта pip-audit: python analyze_audit.py [audit.json]"""
import json
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "audit.json"
with open(path, encoding="utf-8") as f:
    report = json.load(f)

dependencies = report.get("dependencies", [])
with_vulns = 0
total_vulns = 0
for dep in dependencies:
    vulns = dep.get("vulns", [])
    if vulns:
        with_vulns += 1
        total_vulns += len(vulns)
        for v in vulns:
            fixes = ", ".join(v.get("fix_versions", [])) or "нет"
            print(f"  {dep['name']} {dep.get('version', '')}: {v['id']} (исправлено в: {fixes})")

print(f"Записей dependencies: {len(dependencies)}")
print(f"Записей с непустым vulns: {with_vulns}")
print(f"Всего уязвимостей: {total_vulns}")
