import socket
import threading
import queue
import time

target = input("请输入目标IP或域名: ")

# 扫描结果
open_ports = []

# 线程安全队列
port_queue = queue.Queue()

# 开始计时
start_time = time.time()


def scan_port():
    while not port_queue.empty():

        port = port_queue.get()

        try:
            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            sock.settimeout(0.5)

            result = sock.connect_ex(
                (target, port)
            )

            if result == 0:
                print(f"[OPEN] Port {port}")
                open_ports.append(port)

            sock.close()

        except:
            pass

        port_queue.task_done()


# 添加端口
for port in range(1, 65536):
    port_queue.put(port)

# 创建线程
threads = []

THREAD_NUM = 200

for _ in range(THREAD_NUM):

    thread = threading.Thread(
        target=scan_port
    )

    thread.daemon = True

    thread.start()

    threads.append(thread)

# 等待扫描结束
port_queue.join()

end_time = time.time()

print("\n========== Scan Result ==========")

if open_ports:
    print("Open Ports:")
    print(sorted(open_ports))
else:
    print("No open ports found.")

print(
    f"\nScan Time: {end_time - start_time:.2f} seconds"
)