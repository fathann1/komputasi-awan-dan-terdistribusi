"""
Tugas 10 - Load Test Sederhana

Mengirim banyak request konkuren ke Load Balancer (http://localhost:8080)
dan menghitung berapa kali masing-masing instance app menangani request,
untuk membuktikan distribusi beban.

Pemakaian: python load_test.py [total_request] [concurrency]
"""

import sys
import threading
import time
import urllib.request
from collections import Counter

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
CONCURRENCY = int(sys.argv[2]) if len(sys.argv) > 2 else 30

hasil = Counter()
jenis_error = Counter()
latensi = []
lock = threading.Lock()
slot = threading.Semaphore(CONCURRENCY)


def kirim_request():
    mulai = time.perf_counter()
    try:
        with urllib.request.urlopen(TARGET_URL, timeout=5) as resp:
            instance_id = resp.read().decode().rsplit(": ", 1)[1].strip()
        with lock:
            hasil[instance_id] += 1
            latensi.append(time.perf_counter() - mulai)
    except Exception as e:
        with lock:
            hasil["ERROR"] += 1
            jenis_error[str(e)] += 1
    finally:
        slot.release()


def main():
    print(f"Mengirim {TOTAL_REQUESTS} request dengan concurrency {CONCURRENCY} ...")
    start = time.perf_counter()

    threads = []
    for _ in range(TOTAL_REQUESTS):
        slot.acquire()  # menunggu jika sudah ada CONCURRENCY request yang berjalan
        t = threading.Thread(target=kirim_request)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    durasi = time.perf_counter() - start
    assert sum(hasil.values()) == TOTAL_REQUESTS, "ada request yang tidak tercatat"

    print(f"\nSelesai dalam {durasi:.2f} detik ({len(latensi) / durasi:.0f} request sukses/detik)")
    print("Distribusi beban per instance:")
    for instance_id, jumlah in sorted(hasil.items()):
        print(f"  {instance_id}: {jumlah} request")
    if latensi:
        latensi.sort()
        print(
            f"Latensi sukses: rata-rata {sum(latensi) / len(latensi) * 1000:.0f} ms, "
            f"p95 {latensi[int(len(latensi) * 0.95)] * 1000:.0f} ms, "
            f"maks {latensi[-1] * 1000:.0f} ms"
        )
    for pesan, jumlah in jenis_error.most_common():
        print(f"  error {jumlah}x: {pesan}")


if __name__ == "__main__":
    main()
