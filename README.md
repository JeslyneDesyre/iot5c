\# Platform IoT Kelas 5C



\## Kebutuhan

\- Windows, Mosquitto Broker (service berstatus Running)

\- Python 3 dan paho-mqtt: `python -m pip install paho-mqtt`



\## Menjalankan

\- Terima pesan: `python penerima.py`

\- Lihat isi database: `python penerima.py lihat`



\## Uji kirim

```

cd "C:\\Program Files\\mosquitto"

.\\mosquitto\_pub -h localhost -t "iot5/t1/g01-b01/telemetry/inference" -m "halo dari 5C"

```



\## Status

Broker, penerima, dan penyimpanan SQLite berjalan.

`t1` dan `g01-b01` masih contoh, belum disepakati dengan 5A.

