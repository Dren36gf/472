import requests
import threading
import time

SERVER_URL = "http://127.0.0.1:8080"

def send_request(request_id):
    """Один запрос от клиента (работает в своём потоке)"""
    start = time.time()
    try:
        response = requests.get(SERVER_URL)
        elapsed = time.time() - start
        print(f"[Запрос #{request_id}] Ответ за {elapsed:.2f} сек. Текст: {response.text.strip()}")
    except Exception as e:
        print(f"[Запрос #{request_id}] Ошибка: {e}")

def main():
    num_requests = 10
    threads = []
    print(f"Запускаю {num_requests} клиентов одновременно к {SERVER_URL}")
    for i in range(num_requests):
        t = threading.Thread(target=send_request, args=(i+1,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    print("Все клиенты завершили работу.")

if __name__ == "__main__":
    main()