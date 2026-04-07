/* ==============================================================================
   PROJECT  : ESP32 Smart Home Automation System — Rev 3.0
   FILE     : SmartHome_ESP32_LCD.ino
   HARDWARE : ESP32 DevKit v1
              DHT22 Temperature & Humidity Sensor  (GPIO 4)
              4-Channel Relay Module — Active LOW  (GPIO 26, 27, 14, 12)
              4 x TTP223 Touch Sensor Modules      (GPIO 13, 15, 32, 33)
              16x2 I2C LCD — PCF8574 backpack      (GPIO 21=SDA, 22=SCL)
   CLOUD    : Blynk IoT  (blynk.cloud)

   AUTHOR   : Ramakrishna Singidikar

   TTP223 TOUCH SENSOR — HOW IT WORKS:
     The TTP223 is a dedicated capacitive touch IC in a compact module.
     It outputs a DIGITAL signal — no ADC or threshold comparison needed.
       OUT pin = HIGH (3.3V) : pad is being touched
       OUT pin = LOW  (0V)   : pad is not touched
     Default mode: Momentary (non-latching). Output stays HIGH only while
     the finger is present. Rising-edge detection + millis()-based debounce
     (300 ms) converts each touch into exactly one toggle event.
     Wiring: VCC to 3.3V | GND to GND | I/O to ESP32 GPIO (pinMode INPUT)

   FEATURES:
     - Manual ON/OFF via 4 x TTP223 touch sensors (digitalRead, rising edge)
     - Remote ON/OFF via Blynk mobile app (V1=TV V2=AC V3=Light V4=Fan)
     - DHT22 reads Temp and Humidity every 2s -> Blynk V5, V6
     - Auto AC: ON above 30 C, OFF below 25 C (hysteresis, edge logic)
     - LCD Mode 0 INTRO  : Power-on welcome screen (3 seconds)
     - LCD Mode 1 SENSOR : Continuous Temp (Celsius) + Humidity (%) display
     - LCD Mode 2 STATUS : Appliance name + ON/OFF for 2s after any toggle
     - LCD Auto-AC screen: AC Auto ON/OFF + current temp for 3s
     - Non-blocking LCD (millis-based) — Blynk.run() never blocked
     - State sync on Blynk reconnect via Blynk.syncVirtual

   LIBRARIES (install via Arduino IDE Library Manager):
     Blynk                   search "Blynk"
     DHT sensor library      search "DHT sensor library" by Adafruit
     Adafruit Unified Sensor search "Adafruit Unified Sensor"
     LiquidCrystal_I2C       search "LiquidCrystal I2C" by Frank de Brabander
     Wire, WiFi              built-in with ESP32 Arduino Core

   IoT-A REFERENCE MODEL:
     Device Domain  : ESP32 + DHT22 + Relay + TTP223 x4 + 16x2 LCD
     Network Domain : Wi-Fi IEEE 802.11n STA mode + I2C local bus 100kHz
     Service Domain : Blynk IoT Cloud MQTT over TLS 1.2 port 443
     App Domain     : Blynk Mobile App iOS / Android
   ============================================================================== */


/* ---------------------------------------------------------------------------- */
/*  BLYNK CONFIGURATION — must be defined BEFORE any #include                   */
/* ---------------------------------------------------------------------------- */
#define BLYNK_TEMPLATE_ID    "YOUR_TEMPLATE_ID"
#define BLYNK_TEMPLATE_NAME  "SmartHome"
#define BLYNK_AUTH_TOKEN     "YOUR_AUTH_TOKEN"
#define BLYNK_PRINT          Serial


/* ---------------------------------------------------------------------------- */
/*  INCLUDES                                                                     */
/* ---------------------------------------------------------------------------- */
#include <WiFi.h>
#include <BlynkSimpleEsp32.h>
#include <DHT.h>
#include <LiquidCrystal_I2C.h>
#include <Wire.h>


/* ---------------------------------------------------------------------------- */
/*  WI-FI CREDENTIALS                                                            */
/* ---------------------------------------------------------------------------- */
const char* ssid     = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";


/* ---------------------------------------------------------------------------- */
/*  PIN DEFINITIONS                                                              */
/* ---------------------------------------------------------------------------- */

// DHT22
#define DHTPIN        4       // GPIO 4  — DHT22 DATA pin (+ 10k pull-up to 3.3V)
#define DHTTYPE       DHT22

// Relay Module — Active-LOW: LOW = ON, HIGH = OFF
#define RELAY_TV      26      // GPIO 26 — Channel 1 Television
#define RELAY_AC      27      // GPIO 27 — Channel 2 Air Conditioner
#define RELAY_LIGHT   14      // GPIO 14 — Channel 3 Light
#define RELAY_FAN     12      // GPIO 12 — Channel 4 Fan

// TTP223 Touch Sensor Modules
// Each module: VCC->3.3V | GND->GND | I/O->GPIO below
// Output: HIGH when touched, LOW when released (default Mode A, momentary)
// Any standard GPIO works — no special touch-capable pin required
#define TOUCH_TV      13      // GPIO 13 — TTP223 #1 Television
#define TOUCH_AC      15      // GPIO 15 — TTP223 #2 Air Conditioner
#define TOUCH_LIGHT   32      // GPIO 32 — TTP223 #3 Light
#define TOUCH_FAN     33      // GPIO 33 — TTP223 #4 Fan

// I2C LCD: SDA=GPIO 21, SCL=GPIO 22 (configured in Wire.begin inside setup)


/* ---------------------------------------------------------------------------- */
/*  TIMING AND THRESHOLD CONSTANTS                                               */
/* ---------------------------------------------------------------------------- */
#define TEMP_ON_THRESHOLD   30.0    // Celsius — AC auto-ON above this
#define TEMP_OFF_THRESHOLD  25.0    // Celsius — AC auto-OFF below this
#define DEBOUNCE_MS         300     // TTP223 debounce window in milliseconds
                                    // Prevents one touch press from toggling
                                    // multiple times while finger is held down
#define DHT_INTERVAL_MS     2000    // DHT22 minimum read interval (ms)

// No TOUCH_THRESHOLD define needed.
// TTP223 delivers a clean digital HIGH/LOW — use digitalRead(), not touchRead().


/* ---------------------------------------------------------------------------- */
/*  I2C LCD OBJECT                                                               */
/*  If screen is blank: run I2C Scanner sketch, try address 0x3F instead        */
/* ---------------------------------------------------------------------------- */
LiquidCrystal_I2C lcd(0x27, 16, 2);


/* ---------------------------------------------------------------------------- */
/*  LCD STATE MACHINE TYPES AND VARIABLES                                        */
/* ---------------------------------------------------------------------------- */
enum LcdMode {
  MODE_INTRO,    // Power-on welcome — shown for 3 seconds at boot
  MODE_SENSOR,   // Default: live Temp and Humidity from DHT22
  MODE_STATUS    // Event: appliance name + ON/OFF for 2-3 seconds then back
};

LcdMode       lcdMode     = MODE_INTRO;
unsigned long lcdTimer    = 0;
unsigned long statusDurMs = 2000;   // 2000ms manual events, 3000ms auto-AC


/* ---------------------------------------------------------------------------- */
/*  SENSOR AND BLYNK OBJECTS                                                     */
/* ---------------------------------------------------------------------------- */
DHT        dht(DHTPIN, DHTTYPE);
BlynkTimer timer;


/* ---------------------------------------------------------------------------- */
/*  APPLIANCE STATE VARIABLES                                                    */
/* ---------------------------------------------------------------------------- */
bool tvState    = false;
bool acState    = false;
bool lightState = false;
bool fanState   = false;


/* ---------------------------------------------------------------------------- */
/*  SENSOR CACHE                                                                  */
/* ---------------------------------------------------------------------------- */
float lastTemp = 0.0;
float lastHum  = 0.0;


/* ---------------------------------------------------------------------------- */
/*  TTP223 EDGE DETECTION AND DEBOUNCE STATE                                     */
/*                                                                               */
/*  Why rising-edge detection?                                                   */
/*  TTP223 holds OUT HIGH for the entire duration the finger is on the pad.      */
/*  Without edge detection, handleTouch() would toggle the appliance every       */
/*  loop() iteration (thousands of times per second) while touching.             */
/*  Storing the previous state lets us detect only the LOW-to-HIGH transition.   */
/* ---------------------------------------------------------------------------- */
unsigned long lastTouchTV    = 0;
unsigned long lastTouchAC    = 0;
unsigned long lastTouchLight = 0;
unsigned long lastTouchFan   = 0;

bool prevTouchTV    = false;
bool prevTouchAC    = false;
bool prevTouchLight = false;
bool prevTouchFan   = false;


/* ============================================================================ */
/*                          LCD HELPER FUNCTIONS                                 */
/* ============================================================================ */

// Centers string s in a field of 'width' characters (pads with spaces)
String centerStr(String s, int width) {
  int len = s.length();
  if (len >= width) return s.substring(0, width);
  int pad = (width - len) / 2;
  String out = "";
  for (int i = 0; i < pad; i++) out += ' ';
  out += s;
  while ((int)out.length() < width) out += ' ';
  return out;
}

/* ---------------------------------------------------------------------------- */

// MODE_INTRO — shown at boot for 3 seconds while connecting to Wi-Fi
// Row 0: "  Smart  Home   "
// Row 1: " Automation v3.0"
void showIntroScreen() {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print(centerStr("Smart  Home", 16));
  lcd.setCursor(0, 1);
  lcd.print(centerStr("Automation v3.0", 16));
}

/* ---------------------------------------------------------------------------- */

// MODE_SENSOR — default display, refreshed every DHT_INTERVAL_MS
// Row 0: "Temp: 28.5 C    "    or "Temp: ERROR     " on read fail
// Row 1: "Hum:  65.0 %    "    or "Hum:  ERROR     " on read fail
// Only called when lcdMode == MODE_SENSOR to preserve active STATUS screens
void showSensorScreen() {
  lcd.clear();

  lcd.setCursor(0, 0);
  if (isnan(lastTemp)) {
    lcd.print("Temp: ERROR     ");
  } else {
    String row = "Temp: " + String(lastTemp, 1) + " C";
    while ((int)row.length() < 16) row += ' ';
    lcd.print(row);
  }

  lcd.setCursor(0, 1);
  if (isnan(lastHum)) {
    lcd.print("Hum:  ERROR     ");
  } else {
    String row = "Hum:  " + String(lastHum, 1) + " %";
    while ((int)row.length() < 16) row += ' ';
    lcd.print(row);
  }
}

/* ---------------------------------------------------------------------------- */

// MODE_STATUS — triggered on any appliance state change
// isAuto=false (manual / Blynk):
//   Row 0: "  Television    "   Row 1: "  Status: ON    "
// isAuto=true (auto AC):
//   Row 0: "  AC  Auto ON   "   Row 1: "  Temp: 31.2 C  "
// Stays for statusDurMs ms then updateLcdStateMachine() returns to SENSOR
void triggerStatusScreen(String appName, bool state, bool isAuto = false) {
  statusDurMs = isAuto ? 3000 : 2000;
  lcdMode     = MODE_STATUS;
  lcdTimer    = millis();
  lcd.clear();

  if (isAuto) {
    lcd.setCursor(0, 0);
    lcd.print(centerStr("AC Auto " + String(state ? "ON" : "OFF"), 16));
    lcd.setCursor(0, 1);
    lcd.print(centerStr("Temp: " + String(lastTemp, 1) + " C", 16));
  } else {
    lcd.setCursor(0, 0);
    lcd.print(centerStr(appName, 16));
    lcd.setCursor(0, 1);
    lcd.print(centerStr("Status: " + String(state ? "ON" : "OFF"), 16));
  }
}

/* ---------------------------------------------------------------------------- */

// Non-blocking LCD mode transition manager — call every loop()
// MODE_INTRO  -> MODE_SENSOR after 3000ms
// MODE_STATUS -> MODE_SENSOR after statusDurMs (2000 or 3000ms)
void updateLcdStateMachine() {
  unsigned long now = millis();
  if (lcdMode == MODE_INTRO  && (now - lcdTimer) >= 3000UL)      { lcdMode = MODE_SENSOR; showSensorScreen(); }
  if (lcdMode == MODE_STATUS && (now - lcdTimer) >= statusDurMs) { lcdMode = MODE_SENSOR; showSensorScreen(); }
}


/* ============================================================================ */
/*                       RELAY + BLYNK + LCD CENTRAL HELPER                     */
/* ============================================================================ */

// Single function for ALL appliance state changes (touch, Blynk, auto-AC)
// Handles: GPIO relay write, Blynk virtual pin sync, LCD status screen
// Guard: returns immediately if newState matches current state
void setRelay(int pin, bool &state, bool newState, int vPin, String appName) {
  if (state == newState) return;
  state = newState;
  digitalWrite(pin, state ? LOW : HIGH);    // Active-LOW relay module
  Blynk.virtualWrite(vPin, state ? 1 : 0);
  triggerStatusScreen(appName, state);
}


/* ============================================================================ */
/*                         BLYNK VIRTUAL PIN HANDLERS                           */
/* ============================================================================ */

BLYNK_WRITE(V1) { setRelay(RELAY_TV,    tvState,    param.asInt() == 1, V1, "Television"); }
BLYNK_WRITE(V2) { setRelay(RELAY_AC,    acState,    param.asInt() == 1, V2, "Air Cond.");  }
BLYNK_WRITE(V3) { setRelay(RELAY_LIGHT, lightState, param.asInt() == 1, V3, "Light");      }
BLYNK_WRITE(V4) { setRelay(RELAY_FAN,   fanState,   param.asInt() == 1, V4, "Fan");        }

BLYNK_CONNECTED() {
  Blynk.syncVirtual(V1, V2, V3, V4);
  Serial.println("[BLYNK] Connected — all virtual pins synced.");
}


/* ============================================================================ */
/*                       DHT22 READ + AUTO AC CONTROL                           */
/* ============================================================================ */

// Hysteresis: ON at >30C, OFF at <25C — 5C gap prevents relay chattering
// autoControlAC is called inside readDHT every 2 seconds
void autoControlAC(float temperature) {
  if (temperature > TEMP_ON_THRESHOLD && !acState) {
    acState = true;
    digitalWrite(RELAY_AC, LOW);
    Blynk.virtualWrite(V2, 1);
    triggerStatusScreen("Air Cond.", true, true);
    Serial.printf("[AUTO] %.1f C > %.0f C — AC ON\n", temperature, TEMP_ON_THRESHOLD);
  } else if (temperature < TEMP_OFF_THRESHOLD && acState) {
    acState = false;
    digitalWrite(RELAY_AC, HIGH);
    Blynk.virtualWrite(V2, 0);
    triggerStatusScreen("Air Cond.", false, true);
    Serial.printf("[AUTO] %.1f C < %.0f C — AC OFF\n", temperature, TEMP_OFF_THRESHOLD);
  }
}

// Scheduled every DHT_INTERVAL_MS by BlynkTimer
// Reads, validates, caches, sends to Blynk, runs auto-AC, refreshes LCD sensor screen
void readDHT() {
  float temp = dht.readTemperature();
  float hum  = dht.readHumidity();

  if (!isnan(temp)) lastTemp = temp;
  if (!isnan(hum))  lastHum  = hum;

  if (isnan(temp) || isnan(hum)) {
    Serial.println("[DHT] Read ERROR — check wiring and 10k pull-up resistor.");
  } else {
    Serial.printf("[DHT] Temp: %.1f C   Hum: %.1f %%\n", temp, hum);
    Blynk.virtualWrite(V5, temp);
    Blynk.virtualWrite(V6, hum);
    autoControlAC(temp);
  }

  if (lcdMode == MODE_SENSOR) showSensorScreen();
}


/* ============================================================================ */
/*                        TTP223 TOUCH SENSOR POLLING                           */
/* ============================================================================ */

// Reads all 4 TTP223 modules with digitalRead().
// Uses rising-edge detection (prevTouch vars) so a held touch fires only once.
// Debounce (DEBOUNCE_MS) blocks retriggering for 300ms after each toggle.
//
// digitalRead() returns:
//   HIGH (1) = TTP223 OUT is 3.3V = pad is being touched
//   LOW  (0) = TTP223 OUT is 0V   = pad is released
//
// No touchRead(), no TOUCH_THRESHOLD, no analog reading needed.
void handleTouch() {
  unsigned long now = millis();

  bool curTV    = digitalRead(TOUCH_TV);
  bool curAC    = digitalRead(TOUCH_AC);
  bool curLight = digitalRead(TOUCH_LIGHT);
  bool curFan   = digitalRead(TOUCH_FAN);

  // TTP223 #1 — Television: fire on rising edge (LOW->HIGH) + debounce
  if (curTV && !prevTouchTV && (now - lastTouchTV) > DEBOUNCE_MS) {
    lastTouchTV = now;
    setRelay(RELAY_TV, tvState, !tvState, V1, "Television");
    Serial.println("[TTP223] TV toggled -> " + String(tvState ? "ON" : "OFF"));
  }
  prevTouchTV = curTV;

  // TTP223 #2 — Air Conditioner
  if (curAC && !prevTouchAC && (now - lastTouchAC) > DEBOUNCE_MS) {
    lastTouchAC = now;
    setRelay(RELAY_AC, acState, !acState, V2, "Air Cond.");
    Serial.println("[TTP223] AC toggled -> " + String(acState ? "ON" : "OFF"));
  }
  prevTouchAC = curAC;

  // TTP223 #3 — Light
  if (curLight && !prevTouchLight && (now - lastTouchLight) > DEBOUNCE_MS) {
    lastTouchLight = now;
    setRelay(RELAY_LIGHT, lightState, !lightState, V3, "Light");
    Serial.println("[TTP223] Light toggled -> " + String(lightState ? "ON" : "OFF"));
  }
  prevTouchLight = curLight;

  // TTP223 #4 — Fan
  if (curFan && !prevTouchFan && (now - lastTouchFan) > DEBOUNCE_MS) {
    lastTouchFan = now;
    setRelay(RELAY_FAN, fanState, !fanState, V4, "Fan");
    Serial.println("[TTP223] Fan toggled -> " + String(fanState ? "ON" : "OFF"));
  }
  prevTouchFan = curFan;
}


/* ============================================================================ */
/*                                   SETUP                                       */
/* ============================================================================ */

void setup() {
  Serial.begin(115200);
  Serial.println("\n[SYS] ESP32 Smart Home Rev 3.0 (TTP223) Booting...");

  // Relay GPIO — all OFF at boot (HIGH = OFF for active-LOW relay)
  pinMode(RELAY_TV,    OUTPUT); digitalWrite(RELAY_TV,    HIGH);
  pinMode(RELAY_AC,    OUTPUT); digitalWrite(RELAY_AC,    HIGH);
  pinMode(RELAY_LIGHT, OUTPUT); digitalWrite(RELAY_LIGHT, HIGH);
  pinMode(RELAY_FAN,   OUTPUT); digitalWrite(RELAY_FAN,   HIGH);
  Serial.println("[SYS] Relays initialized — all OFF.");

  // TTP223 GPIO — digital INPUT (module drives line, no pull-up needed)
  pinMode(TOUCH_TV,    INPUT);
  pinMode(TOUCH_AC,    INPUT);
  pinMode(TOUCH_LIGHT, INPUT);
  pinMode(TOUCH_FAN,   INPUT);
  Serial.println("[SYS] TTP223 sensors initialized — INPUT mode.");

  // I2C + LCD
  Wire.begin(21, 22);
  lcd.init();
  lcd.backlight();
  showIntroScreen();
  lcdTimer = millis();
  Serial.println("[LCD] Initialized — showing intro screen.");

  // DHT22
  dht.begin();
  Serial.println("[DHT] DHT22 initialized.");

  // Blynk + Wi-Fi (blocking until connected — LCD intro visible during this)
  Serial.print("[SYS] Connecting to Wi-Fi: ");
  Serial.println(ssid);
  Blynk.begin(BLYNK_AUTH_TOKEN, ssid, password);

  // Schedule DHT read every 2 seconds
  timer.setInterval(DHT_INTERVAL_MS, readDHT);
  Serial.println("[SYS] Setup complete — entering main loop.");
}


/* ============================================================================ */
/*                                   LOOP                                        */
/* ============================================================================ */

void loop() {
  Blynk.run();               // Blynk MQTT keep-alive + incoming commands
  timer.run();               // Fires readDHT() every 2 seconds
  handleTouch();             // Poll 4 TTP223 sensors with edge detection
  updateLcdStateMachine();   // Non-blocking LCD mode transitions
}


/* ============================================================================ */
/*                    I2C SCANNER — run as separate sketch                       */
/* ============================================================================ */
/*
  Flash this before the main firmware to discover the LCD I2C address.
  Open Serial Monitor at 115200 baud. Expect: "Found: 0x27" or "Found: 0x3F"

  void setup() {
    Serial.begin(115200);
    Wire.begin(21, 22);
    Serial.println("I2C Scan:");
    for (byte addr = 1; addr < 127; addr++) {
      Wire.beginTransmission(addr);
      if (Wire.endTransmission() == 0) {
        Serial.print("Found: 0x"); Serial.println(addr, HEX);
      }
    }
    Serial.println("Done.");
  }
  void loop() {}
*/


/* ============================================================================ */
/*                            QUICK REFERENCE TABLES                             */
/* ============================================================================ */
/*
  Blynk Virtual Pin Map
  V1  Television    Button Switch  Bidirectional  0=OFF 1=ON
  V2  Air Cond.     Button Switch  Bidirectional  0=OFF 1=ON
  V3  Light         Button Switch  Bidirectional  0=OFF 1=ON
  V4  Fan           Button Switch  Bidirectional  0=OFF 1=ON
  V5  Temperature   Gauge Label    ESP32 to App   Float 0-50 Celsius
  V6  Humidity      Gauge Label    ESP32 to App   Float 0-100 %

  GPIO Wiring Summary
  GPIO  4    DHT22 DATA           10k pull-up to 3.3V
  GPIO 12    Relay IN4 Fan        Active-LOW output
  GPIO 13    TTP223 #1 OUT TV     Digital INPUT 3.3V when touched
  GPIO 14    Relay IN3 Light      Active-LOW output
  GPIO 15    TTP223 #2 OUT AC     Digital INPUT 3.3V when touched
  GPIO 21    LCD SDA              PCF8574 I2C backpack
  GPIO 22    LCD SCL              PCF8574 I2C backpack
  GPIO 26    Relay IN1 TV         Active-LOW output
  GPIO 27    Relay IN2 AC         Active-LOW output
  GPIO 32    TTP223 #3 OUT Light  Digital INPUT
  GPIO 33    TTP223 #4 OUT Fan    Digital INPUT
  3.3V       DHT22 VCC + TTP223 VCC all 4 modules
  5V VIN     Relay VCC + LCD VCC
  GND        Common ground all modules
*/
