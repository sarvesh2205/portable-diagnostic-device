#include <Arduino.h>
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>

const char* ssid = "Wokwi-GUEST";
const char* password = "";

const char* SERVER_URL =
  "https://unsonorous-denver-fleshless.ngrok-free.dev/upload";

void setup() {
  WiFi.begin(ssid, password);

  // 🔴 HARD WAIT FOR WIFI (NO SILENT FAILURES)
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }

  WiFiClientSecure client;
  client.setInsecure();   // HTTPS for ngrok

  HTTPClient http;
  http.begin(client, SERVER_URL);
  http.addHeader("Content-Type", "application/json");

  String payload =
    "{"
    "\"device_id\":\"WOKWI-TEST\","
    "\"encrypted_data\":\"ABC\","
    "\"timestamp\":123"
    "}";

  http.POST(payload);
  http.end();
}

void loop() {
  // nothing
}

