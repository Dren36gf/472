import socket
import time
import threading

def read_http_request(client_socket):
    """Читает HTTP-запрос до конца заголовков (пустая строка)"""
    request = b''
    while True:
        chunk = client_socket.recv(1024)
        if not chunk:
            break
        request += chunk
        if b'\r\n\r\n' in request:
            break
    return request

def handle_client(client_socket, addr):
    try:
        # 1. Читаем ВЕСЬ запрос (чтобы клиент не злился)
        request = read_http_request(client_socket)
        print(f"[Поток {threading.current_thread().name}] Клиент {addr} прислал запрос")
        
        # 2. Долгая работа
        print(f"[Поток {threading.current_thread().name}] Сплю 10 секунд...")
        time.sleep(10)
        
        # 3. Формируем ответ
        response_body = (f"Привет от потока {threading.current_thread().name}!\n"
                         f"Время: {time.ctime()}\n")
        response = (f"HTTP/1.1 200 OK\r\n"
                    f"Content-Length: {len(response_body)}\r\n"
                    f"Connection: close\r\n"   # Говорим клиенту: не держи соединение
                    f"\r\n{response_body}")
        client_socket.send(response.encode())
    except Exception as e:
        print(f"Ошибка при обработке {addr}: {e}")
    finally:
        client_socket.close()
        print(f"[Поток {threading.current_thread().name}] Закончил с {addr}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', 8080))
    server.listen(5)
    print("Базовый многопоточный сервер запущен на http://127.0.0.1:8080")
    
    while True:
        client_socket, addr = server.accept()
        print(f"Новый клиент {addr}")
        client_thread = threading.Thread(target=handle_client, args=(client_socket, addr))
        client_thread.start()

if __name__ == "__main__":
    start_server()