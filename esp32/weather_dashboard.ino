#include <WiFi.h>
#include <WebServer.h>

// =====================================
// WIFI CREDENTIALS
// =====================================

const char* ssid = "S23 Ultra";
const char* password = "11111111";



WebServer server(80);



String predTemp = "--";
String predRain = "--";
String predWind = "--";


void handleRoot() {

  String page = "";

  page += "<!DOCTYPE html>";
  page += "<html>";

  page += "<head>";

  page += "<meta http-equiv='refresh' content='2'>";

  page += "<title>FPGA Weather Dashboard</title>";

  page += "<style>";

  page += "body {";
  page += "font-family: Arial;";
  page += "background-color: #0b132b;";
  page += "color: white;";
  page += "text-align: center;";
  page += "padding-top: 50px;";
  page += "}";

  page += ".card {";
  page += "background-color: #1c2541;";
  page += "margin: auto;";
  page += "padding: 30px;";
  page += "width: 400px;";
  page += "border-radius: 15px;";
  page += "}";

  page += "h1 { color: #5bc0be; }";

  page += "h2 { margin: 20px; }";

  page += "</style>";

  page += "</head>";

  page += "<body>";

  page += "<div class='card'>";

  page += "<h1>FPGA Weather Forecast</h1>";

  page += "<h2>Temperature: ";
  page += predTemp;
  page += " °C</h2>";

  page += "<h2>Rainfall: ";
  page += predRain;
  page += "</h2>";

  page += "<h2>Wind Level: ";
  page += predWind;
  page += "</h2>";

  page += "</div>";

  page += "</body>";

  page += "</html>";

  server.send(200, "text/html", page);
}


void setup() {

  Serial.begin(115200);

  WiFi.begin(ssid, password);

  Serial.println("");

  Serial.println("Connecting to WiFi...");

  while (WiFi.status() != WL_CONNECTED) {

    delay(500);

    Serial.print(".");

  }

  Serial.println("");

  Serial.println("WiFi Connected!");

  Serial.print("ESP32 IP Address: ");

  Serial.println(WiFi.localIP());



  server.on("/", handleRoot);

  server.begin();

  Serial.println("Web Server Started!");
}



void loop() {

  server.handleClient();



  if (Serial.available()) {

    String data = Serial.readStringUntil('\n');

    int firstComma = data.indexOf(',');

    int secondComma = data.indexOf(',', firstComma + 1);

    if (firstComma > 0 && secondComma > 0) {

      predTemp = data.substring(0, firstComma);

      predRain = data.substring(firstComma + 1, secondComma);

      predWind = data.substring(secondComma + 1);

      Serial.println("Updated Predictions!");

    }
  }
}