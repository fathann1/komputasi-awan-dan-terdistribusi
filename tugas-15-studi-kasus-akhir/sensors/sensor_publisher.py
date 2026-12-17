"""
Tugas 15 - Simulasi Sensor Smart City

Beberapa "sensor" (thread berbeda) mengirim data periodik ke RabbitMQ.
Pastikan `docker compose up -d` sudah jalan.
"""

import pika
import json
import random
import threading
import time

QUEUE_NAME = "data_sensor"

SENSOR_LIST = [
    {"id": "sensor-lampu-01", "tipe": "lampu_jalan"},
    {"id": "sensor-udara-01", "tipe": "kualitas_udara"},
    {"id": "sensor-parkir-01", "tipe": "okupansi_parkir"},
]


def buat_channel():
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.confirm_delivery()  # basic_publish gagal dengan error jika broker tidak menerima pesan
    return connection, channel


def baca_nilai_sensor(tipe: str) -> float:
    if tipe == "lampu_jalan":
        return random.randint(0, 1)  # 0 = mati, 1 = nyala
    if tipe == "kualitas_udara":
        return random.uniform(20, 200)  # AQI
    if tipe == "okupansi_parkir":
        return random.randint(0, 50)  # slot terisi
    raise ValueError(f"Tipe sensor tidak dikenal: {tipe}")


def jalankan_sensor(sensor: dict):
    connection, channel = buat_channel()
    try:
        while True:
            pesan = {
                "sensor_id": sensor["id"],
                "tipe": sensor["tipe"],
                "nilai": baca_nilai_sensor(sensor["tipe"]),
                "timestamp": time.time(),
            }
            channel.basic_publish(
                exchange="",
                routing_key=QUEUE_NAME,
                body=json.dumps(pesan),
                properties=pika.BasicProperties(delivery_mode=2),  # pesan ditulis ke disk broker
            )
            print(f"[{sensor['id']}] terkirim: {pesan['nilai']:.2f}", flush=True)
            time.sleep(random.uniform(2, 5))
    finally:
        connection.close()


def main():
    threads = []
    for sensor in SENSOR_LIST:
        t = threading.Thread(target=jalankan_sensor, args=(sensor,), daemon=True)
        threads.append(t)
        t.start()

    print(f"{len(SENSOR_LIST)} sensor berjalan, kirim data ke queue '{QUEUE_NAME}'. Ctrl+C untuk berhenti.")
    while True:
        time.sleep(60)


if __name__ == "__main__":
    main()
