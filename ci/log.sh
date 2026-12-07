# Протокол команд для отчёта: run ФАЙЛ "команда"
# Пишет в ФАЙЛ строку "$ команда", весь вывод и код завершения; шаг CI не прерывает.
run() {
  local f="$1"; shift
  mkdir -p "$(dirname "$f")"
  echo "\$ $*" | tee -a "$f"
  set +e
  bash -c "$*" 2>&1 | tee -a "$f"
  RC=${PIPESTATUS[0]}
  set -e
  echo "[код завершения: $RC]" | tee -a "$f"
  echo | tee -a "$f"
}
# wait_http URL: ждёт ответа сервера до 30 с
wait_http() {
  for i in $(seq 1 60); do curl -s -o /dev/null "$1" && return 0; sleep 0.5; done
  echo "server did not start: $1"; return 1
}
