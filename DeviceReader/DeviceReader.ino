unsigned long lastRead = 0;
int reading = 20;

void setup() {
  Serial.begin(9600);                                                                   
}

void loop() {
  unsigned long now = millis();

  if (now - lastRead >= 2000) {
    lastRead = now;

    Serial.println(reading);

    reading++;
    if (reading > 30) {
      reading = 20;
    }
  }
}
