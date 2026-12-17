"""Penerima MQTT sederhana: simpan semua pesan iot5/# ke database SQLite.
Jalankan : python penerima.py          (menerima pesan)
           python penerima.py lihat    (menampilkan isi database)
"""
import datetime, pathlib, sqlite3, sys
import paho.mqtt.client as mqtt

db = sqlite3.connect(pathlib.Path(__file__).with_name("iot5.db"), check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS pesan("
           "id INTEGER PRIMARY KEY, waktu_terima TEXT, topik TEXT, isi TEXT)")

if "lihat" in sys.argv:
    for baris in db.execute("SELECT * FROM pesan ORDER BY id"):
        print(*baris, sep=" | ")
    sys.exit()

def tersambung(klien, data, flags, kode, props):
    klien.subscribe("iot5/#", qos=1)
    print("Menunggu pesan... (tekan Ctrl+C untuk berhenti)", flush=True)

def diterima(klien, data, p):
    waktu = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    isi = p.payload.decode("utf-8", errors="replace")
    with db:
        nomor = db.execute("INSERT INTO pesan(waktu_terima,topik,isi) VALUES(?,?,?)",
                           (waktu, p.topic, isi)).lastrowid
    print(f"TERSIMPAN #{nomor} | {waktu} | {p.topic} | {isi}", flush=True)

klien = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
klien.on_connect = tersambung
klien.on_message = diterima
klien.connect("localhost", 1883)
try:
    klien.loop_forever()
except KeyboardInterrupt:
    print("Selesai.")
