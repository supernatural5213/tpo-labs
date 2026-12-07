from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial


class SecureHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # Запрет «угадывания» MIME-типа браузером
        self.send_header("X-Content-Type-Options", "nosniff")
        # Не передавать адрес страницы в заголовке Referer при переходах
        self.send_header("Referrer-Policy", "no-referrer")
        super().end_headers()


ThreadingHTTPServer(("127.0.0.1", 8002),
                    partial(SecureHandler, directory="site")).serve_forever()
