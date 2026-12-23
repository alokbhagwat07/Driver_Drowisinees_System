#include <WiFi.h>

const char* ssid = "Qunata's LapTop";
const char* password = "00000000";

WiFiServer server(80);

// Motor pins
#define IN1 18
#define IN2 19
#define IN3 4
#define IN4 5

// Alert pins
#define LED 21
#define BUZZER 23

void moveForward();
void stopMotors();

void setup() {

  Serial.begin(115200);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);

  pinMode(LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  // Default state
  moveForward();

  // Connect to WiFi
  WiFi.begin(ssid, password);

  Serial.print("Connecting");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi Connected");
  Serial.print("ESP32 IP: ");
  Serial.println(WiFi.localIP());

  // Start server
  server.begin();
}

void loop() {

  WiFiClient client = server.available();

  if (client) {

    Serial.println("Client Connected");

    String request = client.readStringUntil('\r');

    Serial.println(request);

    client.flush();

    // ===== URL Commands =====

    if (request.indexOf("/ON") != -1) {

      stopMotors();

      digitalWrite(LED, HIGH);
      digitalWrite(BUZZER, HIGH);

      Serial.println("STOP");
    }

    if (request.indexOf("/OFF") != -1) {

      moveForward();

      digitalWrite(LED, LOW);
      digitalWrite(BUZZER, LOW);

      Serial.println("RUN");
    }

    // Send simple response
    client.println("HTTP/1.1 200 OK");
    client.println("Content-Type: text/plain");
    client.println();
    client.println("OK");

    delay(1);
    client.stop();
  }
}

// Forward
void moveForward() {

  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);

  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
}

// Stop
void stopMotors() {

  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);

  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}