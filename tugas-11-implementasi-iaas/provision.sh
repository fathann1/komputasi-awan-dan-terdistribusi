#!/bin/bash
# Tugas 11 - Backup otomatis terjadwal
#
#   provision.sh          dijalankan saat "VM" menyala: siapkan folder, pasang cron
#   provision.sh backup   dijalankan cron tiap menit: satu kali backup

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"
SIMPAN=3 # jumlah backup terbaru yang dipertahankan

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

backup() {
    local arsip
    arsip="$BACKUP_DIR/backup-$(date +%Y%m%d-%H%M%S).tar.gz"

    # Tulis ke .tmp dulu supaya arsip yang gagal di tengah jalan tidak dianggap backup sah.
    if ! tar -czf "$arsip.tmp" -C "$SOURCE_DIR" . || ! tar -tzf "$arsip.tmp" > /dev/null; then
        rm -f "$arsip.tmp"
        log "GAGAL: backup tidak dibuat, backup lama tidak disentuh"
        exit 1
    fi
    mv "$arsip.tmp" "$arsip"
    log "Backup selesai: $(basename "$arsip") ($(stat -c %s "$arsip") byte)"

    ls -1t "$BACKUP_DIR"/backup-*.tar.gz | tail -n +$((SIMPAN + 1)) | while read -r lama; do
        rm "$lama"
        log "Backup lama dihapus: $(basename "$lama")"
    done
}

if [ "${1:-}" = "backup" ]; then
    backup
    exit 0
fi

log "Provisioning dimulai - simulasi VM baru menyala"

mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"
if [ -z "$(ls -A "$SOURCE_DIR")" ]; then
    echo "id_pesanan,total" > "$SOURCE_DIR/pesanan.csv" # data contoh
fi

# Tiap menit supaya cepat teramati. Untuk produksi, mis. "0 2 * * *" (tiap jam 02.00).
echo "* * * * * root /opt/provision/provision.sh backup > /dev/null 2>&1" > /etc/cron.d/backup
chmod 644 /etc/cron.d/backup
cron
log "Cron aktif, backup terjadwal tiap menit"

backup
log "Provisioning selesai"

# Menjaga container tetap hidup sekaligus menampilkan log di `docker logs`.
exec tail -n 0 -F "$LOG_FILE"
