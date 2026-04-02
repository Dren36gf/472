import socket
import time
from concurrent.futures import ThreadPoolExecutor

def read_http_request(client_socket):
    request = b''
    try:
        while True:
            chunk = client_socket.recv(1024)
            if not chunk:
                break
            request += chunk
            if b'\r\n\r\n' in request:
                break
    except:
        pass
    return request

def handle_client(client_socket, addr):
    try:
        request = read_http_request(client_socket)
        print(f"[Пул] Обрабатываю клиента {addr}")
        time.sleep(10)
        
        response_body = f"Привет от пула! Клиент {addr} обслужен.\n"
        response = (f"HTTP/1.1 200 OK\r\n"
                    f"Content-Length: {len(response_body)}\r\n"
                    f"Connection: close\r\n"
                    f"\r\n{response_body}")
        client_socket.send(response.encode())
    except Exception as e:
        print(f"Ошибка с {addr}: {e}")
    finally:
        try:
            client_socket.close()
        except:
            pass
        print(f"[Пул] Закончил с {addr}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', 8080))
    server.listen(100)   # Увеличили очередь с 5 до 100
    print("Сервер с пулом потоков (max_workers=3) запущен на http://127.0.0.1:8080")
    
    with ThreadPoolExecutor(max_workers=3) as executor:
        while True:
            try:
                client_socket, addr = server.accept()
                print(f"Новый клиент {addr} поставлен в очередь")
                executor.submit(handle_client, client_socket, addr)
            except Exception as e:
                print(f"Ошибка в accept(): {e}")
                continue  # Не падаем, продолжаем принимать

if __name__ == "__main__":
    start_server()