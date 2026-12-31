import time
import sqlite3
import serial
import paho.mqtt.client as mqtt

db = sqlite3.connect("readings.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS queue (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        reading TEXT NOT NULL
    )
""")
db.commit()

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.reconnect_delay_set(min_delay=1, max_delay=10)
client.connect_async("127.0.0.1", 1883, 60)
client.loop_start()

try:
    with serial.Serial("COM5", 9600, timeout=0.2) as arduino:
        print("Arduino connected")

        while True:
            line = arduino.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if line:
                value = line.split(":")[-1].strip()
                if value.isdigit():
                    db.execute(
                        "INSERT INTO queue (reading) VALUES (?)",
                        (value,)
                    )
                    db.commit()
                    print("Buffered:", value)

            if client.is_connected():
                row = db.execute(
                    "SELECT id, reading FROM queue ORDER BY id LIMIT 1"
                ).fetchone()

                if row:
                    try:
                        info = client.publish(
                            "device/readings", row[1], qos=1
                        )
                        info.wait_for_publish(timeout=1)

                        if info.is_published():
                            db.execute(
                                "DELETE FROM queue WHERE id = ?",
                                (row[0],)
                            )
                            db.commit()
                            print("Published:", row[1])
                    except (RuntimeError, ValueError) as error:
                        print("Publish retry:", error)

except KeyboardInterrupt:
    print("Bridge stopped")
finally:
    client.disconnect()
    client.loop_stop()
    db.close()