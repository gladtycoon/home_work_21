from http.server import HTTPServer, BaseHTTPRequestHandler
import os


class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Обработка GET-запросов"""
        try:
            # Определяем путь к файлу
            file_path = 'templates/contacts.html'

            # Проверяем существование файла
            if not os.path.exists(file_path):
                self.send_error(404, f"Файл не найден: {file_path}")
                return

            # Чтение HTML-файла
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()

            # Отправка ответа
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))

        except FileNotFoundError:
            self.send_error(404, "Файл не найден")
        except PermissionError:
            self.send_error(403, "Нет доступа к файлу")
        except Exception as e:
            self.send_error(500, f"Ошибка сервера: {str(e)}")

    def do_POST(self):
        """Обработка POST-запросов (если понадобится)"""
        self.send_error(405, "Метод POST не поддерживается")

    def log_message(self, format, *args):
        """Отключение логов для чистоты вывода"""
        pass


def run_server(port=8000):
    """Запуск HTTP-сервера"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHandler)
    print(f'Сервер запущен на порту {port}')
    print(f'Откройте http://localhost:{port} в браузере')
    print('Нажмите Ctrl+C для остановки сервера')

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nСервер остановлен')
        httpd.server_close()


if __name__ == '__main__':
    run_server()