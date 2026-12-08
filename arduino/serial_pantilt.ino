#include <Servo.h>

Servo panServo;
Servo tiltServo;

const int PAN_PIN = 10;
const int TILT_PIN = 11;

String inputBuffer = "";
bool readingPacket = false;

void setup() {
Serial.begin(115200);
panServo.attach(PAN_PIN);
tiltServo.attach(TILT_PIN);

panServo.write(90);
tiltServo.write(90);
inputBuffer.reserve(32);
}

void loop() {
while (Serial.available() > 0) {
char c = (char)Serial.read();

if (c == '<') {
  inputBuffer = "";
  readingPacket = true;
} else if (c == '>') {
  if (readingPacket) {
    parseAndMove(inputBuffer);
    readingPacket = false;
  }
} else if (readingPacket && c != '\n' && c != '\r') {
  inputBuffer += c;
}
}
}

void parseAndMove(const String& payload) {
int commaIndex = payload.indexOf(',');
if (commaIndex <= 0) return;

int panAngle = payload.substring(0, commaIndex).toInt();
int tiltAngle = payload.substring(commaIndex + 1).toInt();

panAngle = constrain(panAngle, 0, 180);
tiltAngle = constrain(tiltAngle, 0, 180);

panServo.write(panAngle);
tiltServo.write(tiltAngle);
}
