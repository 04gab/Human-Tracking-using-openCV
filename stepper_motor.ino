#include <Servo.h>

Servo myServo;

//double setpoint = 90;    // Desired angle (degrees)
double input = 0;        // Measured angle (sensor)
double output = 0;       // Output to servo

void setup() {
  myServo.attach(9);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available() > 0) {
    int recievedValue = Serial.parseInt();
    int setpoint = recievedValue;
    Serial.print("Setpoint update to: ");
    Serial.println(setpoint);
   
    myServo.write(setpoint);
    delay(100); // Small delay
  } 
}

// TEST MOTOR
// #include <Servo.h>

// Servo Servo1;

// double setpoint = 90;    // Desired angle (degrees)
// double input = 0;        // Measured angle (sensor)
// double output = 0;       // Output to servo

// void setup() {
//   Servo1.attach(9);
        
//   Serial.begin(9600);
// }

// void loop() {
//     setpoint = random(-50, 50);
//     Serial.print("Setpoint update to: ");
//     Serial.println(setpoint);
//     Servo1.write(setpoint);
//     delay(100); // Small delay
  
// }





