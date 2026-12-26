import socket
import ssl
import time
import statistics

HOST = "www.google.com"
PORT = 443
ROUNDS = 5


def measure():
    # 1. DNS lookup
    start = time.perf_counter()
    address_info = socket.getaddrinfo(HOST, PORT, type=socket.SOCK_STREAM)
    dns_ms = (time.perf_counter() - start) * 1000

    ip = address_info[0][4][0]

    # 2. TCP handshake
    start = time.perf_counter()
    tcp_socket = socket.create_connection((ip, PORT), timeout=10)
    tcp_ms = (time.perf_counter() - start) * 1000

    # 3. TLS handshake
    context = ssl.create_default_context()

    start = time.perf_counter()
    tls_socket = context.wrap_socket(
        tcp_socket,
        server_hostname=HOST
    )
    tls_ms = (time.perf_counter() - start) * 1000

    total_ms = dns_ms + tcp_ms + tls_ms

    tls_socket.close()

    return dns_ms, tcp_ms, tls_ms, total_ms


results = []

for i in range(ROUNDS):
    try:
        dns, tcp, tls, total = measure()

        results.append((dns, tcp, tls, total))

        print(
            f"Round {i + 1}: "
            f"DNS={dns:.2f} ms, "
            f"TCP={tcp:.2f} ms, "
            f"TLS={tls:.2f} ms, "
            f"Total={total:.2f} ms"
        )

    except Exception as error:
        print(f"Round {i + 1} failed: {error}")


if results:
    print("\nAverages:")

    for index, name in enumerate(["DNS", "TCP", "TLS", "Total"]):
        values = [result[index] for result in results]
        print(f"{name}: {statistics.mean(values):.2f} ms")