# Simulasi "VM Linux kustom" - pakai base image OS penuh, BUKAN slim/alpine,
# supaya mendekati pengalaman provisioning VM (banyak tool tersedia).
FROM ubuntu:22.04

# tar dan gzip sudah ada di base image, hanya cron yang perlu ditambahkan.
RUN apt-get update && apt-get install -y cron && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

COPY provision.sh .
RUN chmod +x provision.sh

# Berjalan otomatis saat container start, seperti user data script di EC2.
ENTRYPOINT ["./provision.sh"]
