"""
Tugas 15 - Processor: konsumsi data sensor dari RabbitMQ, simpan ke MinIO
sebagai object JSON (simulasi menyimpan data ke "cloud storage").
"""

import pika
import json
import io
import os
from datetime import datetime
from minio import Minio

QUEUE_NAME = "data_sensor"
BUCKET_NAME = "smart-city-data"

minio_client = Minio(
    os.environ.get("MINIO_ENDPOINT", "localhost:9000"),
    access_key=os.environ.get("MINIO_ACCESS_KEY", "minioadmin"),
    secret_key=os.environ.get("MINIO_SECRET_KEY", "minioadmin"),
    secure=False,
)


def pastikan_bucket_ada():
    if not minio_client.bucket_exists(BUCKET_NAME):
        minio_client.make_bucket(BUCKET_NAME)


def simpan_ke_minio(pesan: dict):
    """Simpan satu data sensor sebagai object JSON terpisah di MinIO."""
    # Nama dari waktu baca sensor, bukan waktu simpan: pesan yang dikirim ulang
    # RabbitMQ menimpa object yang sama, tidak membuat duplikat.
    waktu = datetime.fromtimestamp(pesan["timestamp"])
    nama_object = f"{pesan['sensor_id']}/{waktu.strftime('%Y%m%d-%H%M%S-%f')}.json"
    data_bytes = json.dumps(pesan).encode()

    minio_client.put_object(
        BUCKET_NAME, nama_object, io.BytesIO(data_bytes), len(data_bytes), content_type="application/json"
    )
    print(f"  tersimpan: {nama_object}", flush=True)


def callback(ch, method, properties, body):
    pesan = json.loads(body)
    print(f"Menerima data dari {pesan['sensor_id']}: {pesan['nilai']:.2f}")
    simpan_ke_minio(pesan)
    # Ack paling akhir: jika processor mati sebelum baris ini, pesan diproses ulang.
    ch.basic_ack(delivery_tag=method.delivery_tag)


def main():
    pastikan_bucket_ada()

    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)
    print(f"Menunggu data sensor dari queue '{QUEUE_NAME}'... (Ctrl+C untuk berhenti)", flush=True)
    channel.start_consuming()


if __name__ == "__main__":
    main()
