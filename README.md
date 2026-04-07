\# 🏠 ESP32 Smart Home Automation System (IoT)


An end-to-end \*\*IoT-based Smart Home Automation System\*\* built using \*\*ESP32\*\*, integrating sensors, actuators, and cloud control via \*\*Blynk IoT\*\*.

This project demonstrates a real-world embedded system with \*\*edge processing + cloud integration\*\*, suitable for academic projects and interviews.

\---


ESP32 Smart Home Automation System using IoT (Blynk + Sensors + LCD)

This project implements a complete IoT-based smart home automation system using an ESP32 microcontroller. It enables both manual (touch-based) and remote (mobile app) control of household appliances, along with real-time environmental monitoring.

The system integrates multiple hardware components and cloud services to provide a reliable, responsive, and user-friendly automation solution.


\## 🚀 Features



\### 🔘 Manual Control (Touch Sensors)



\* 4 × TTP223 capacitive touch modules

\* Rising-edge detection with debounce logic

\* Reliable single-toggle per touch



\### 📱 Remote Control (Blynk App)



\* Control appliances from mobile app

\* Virtual pins:



&#x20; \* V1 → TV

&#x20; \* V2 → AC

&#x20; \* V3 → Light

&#x20; \* V4 → Fan

\* Real-time state synchronization



\### 🌡️ Environmental Monitoring



\* DHT22 sensor

\* Reads:



&#x20; \* Temperature (°C)

&#x20; \* Humidity (%)

\* Updates every 2 seconds

\* Sent to:



&#x20; \* V5 → Temperature

&#x20; \* V6 → Humidity



\### ❄️ Smart Auto AC Control



\* ON above \*\*30°C\*\*

\* OFF below \*\*25°C\*\*

\* Uses \*\*hysteresis (5°C gap)\*\* to avoid relay chattering



\### 🖥️ LCD Display (16x2 I2C)



\* Intro screen at startup

\* Live sensor display

\* Appliance status feedback

\* Auto AC notifications



\### ⚡ Non-Blocking System



\* Uses `millis()` instead of delay

\* Smooth multitasking:



&#x20; \* Blynk communication

&#x20; \* Sensor reading

&#x20; \* Touch detection

&#x20; \* LCD updates



\---



\## 🧰 Hardware Components



\* ESP32 DevKit v1

\* DHT22 Temperature \& Humidity Sensor

\* 4-Channel Relay Module (Active LOW)

\* 4 × TTP223 Touch Sensors

\* 16×2 I2C LCD (PCF8574)



\---



\## 🔌 Pin Configuration



| Component                  | GPIO             |

| -------------------------- | ---------------- |

| DHT22                      | 4                |

| Relay (TV, AC, Light, Fan) | 26, 27, 14, 12   |

| Touch Sensors              | 13, 15, 32, 33   |

| LCD (I2C)                  | SDA: 21, SCL: 22 |



\---



\## ☁️ IoT Architecture



\* \*\*Device Layer:\*\* ESP32 + Sensors + Relays

\* \*\*Network Layer:\*\* Wi-Fi (802.11n)

\* \*\*Cloud Layer:\*\* Blynk IoT (MQTT over TLS)

\* \*\*Application Layer:\*\* Blynk Mobile App



\---



\## 📦 Libraries Used



Install via Arduino IDE Library Manager:



\* Blynk

\* DHT sensor library (Adafruit)

\* Adafruit Unified Sensor

\* LiquidCrystal\_I2C (Frank de Brabander)

\* WiFi (built-in)

\* Wire (built-in)



\---



\## 🛠️ Setup Instructions



\### 1️⃣ Install ESP32 Board



\* Open Arduino IDE

\* Install ESP32 board package



\### 2️⃣ Install Libraries



Install all required libraries from Library Manager



\### 3️⃣ Configure Code



Update:



```cpp

\#define BLYNK\_AUTH\_TOKEN "YourToken"

const char\* ssid = "YourWiFi";

const char\* password = "YourPassword";

```



\### 4️⃣ Upload Code



\* Select board: \*\*ESP32 Dev Module\*\*

\* Upload the `.ino` file



\### 5️⃣ Open Serial Monitor



\* Baud rate: \*\*115200\*\*



\---



\## 📱 Blynk Dashboard Setup



| Virtual Pin | Widget | Function    |

| ----------- | ------ | ----------- |

| V1          | Button | TV          |

| V2          | Button | AC          |

| V3          | Button | Light       |

| V4          | Button | Fan         |

| V5          | Gauge  | Temperature |

| V6          | Gauge  | Humidity    |



\---



\## 🧠 Key Concepts Demonstrated



\* Embedded Firmware Design

\* GPIO \& Peripheral Interfacing

\* I2C Communication

\* MQTT-based IoT Communication

\* Edge Computing + Cloud Integration

\* State Machines (LCD control)

\* Debouncing \& Event Handling



\---



\## 📁 Project Structure



```

📦 ESP32-Smart-Home

&#x20;┣ 📜 ESP32\_SmartHome\_Blynk\_Using\_IOT.ino

&#x20;┣ 📜 gen\_all\_diagrams.py

&#x20;┣ 📁 IOT Level 10 Steps Design Diagrams/

&#x20;┗ 📜 README.md

```



\---



\## 🎯 Use Cases



\* Smart Home Automation

\* IoT Academic Projects (BITS WILP)

\* Embedded Systems Learning

\* Interview Preparation (Firmware + IoT roles)



\---



\## 👨‍💻 Author



\*\*Ramakrishna Singidikar\*\*



\---



\## ⭐ Highlights



\* Clean modular design

\* Real-time cloud + local control

\* Industry-relevant architecture

\* Fully documented and structured



\---



\## 📌 Future Improvements



\* Add OTA firmware updates

\* Voice control integration (Alexa / Google Assistant)

\* Mobile notifications

\* Energy consumption monitoring



\---



⭐ If you found this project useful, consider giving it a star!



