# Network Connected Device

Arduino UNO sends demo readings over USB to a Python bridge.
The bridge publishes readings to a local MQTT broker (Mosquitto).

## Features
- MQTT publishing
- SQLite buffering while the broker is offline
- Automatic MQTT reconnection

## Run
1. Install Python and Mosquitto.
2. Install dependencies with `pip install pyserial paho-mqtt`.
3. Connect Arduino UNO and close Serial Monitor.
4. Update the COM port in `mqtt_bridge.py` if needed.
5. Run `python mqtt_bridge.py`.

## MQTT topic
`device/readings`

## Test
Stop and start Mosquitto to test offline buffering and reconnection.