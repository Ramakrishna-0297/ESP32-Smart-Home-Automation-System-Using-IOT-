"""
ESP32 Smart Home Automation — IoT Assignment Diagrams
Generates all 10 step diagrams using Python matplotlib
Output: /home/claude/diagrams/ directory
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe
import numpy as np
import os

output_dir = os.path.join(os.getcwd(), "diagrams")
os.makedirs(output_dir, exist_ok=True)

BG   = 'white'
BLK  = '#1a1a1a'
GRAY = '#555555'
LG   = '#888888'
BOX1 = '#1565C0'   # deep blue
BOX2 = '#00897B'   # teal
BOX3 = '#E65100'   # orange
BOX4 = '#6A1B9A'   # purple
BOX5 = '#283593'
LITE = '#E3F2FD'
LITE2= '#E8F5E9'
LITE3= '#FFF3E0'
LITE4= '#F3E5F5'

def save(fig, name):
    fig.savefig(os.path.join(output_dir, name), dpi=300, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close(fig)
    print(f'  Saved {name}')

def box(ax, x, y, w, h, text, fc='#1565C0', tc='white', fs=10, bold=True, radius=0.02):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad={radius}',
                        facecolor=fc, edgecolor='#333333', linewidth=0.8)
    ax.add_patch(p)
    ax.text(x+w/2, y+h/2, text, ha='center', va='center',
            color=tc, fontsize=fs, fontweight='bold' if bold else 'normal',
            wrap=True, multialignment='center')

def arrow(ax, x1, y1, x2, y2, color='#333333', lw=1.2, style='->', label=''):
    ax.annotate('', xy=(x2,y2), xytext=(x1,y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw))
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.01, my+0.01, label, fontsize=7, color=GRAY, ha='center')

# =============================================================================
# STEP 1 — Requirements Specification Diagram
# =============================================================================
print('Step 1...')
fig, ax = plt.subplots(figsize=(11, 7), facecolor=BG)
ax.set_xlim(0, 11); ax.set_ylim(0, 7); ax.axis('off')
ax.set_title('Step 1 — Purpose & Requirements Specification\nESP32 Smart Home Automation System',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

# Center system box
box(ax, 3.8, 2.8, 3.4, 1.2, 'ESP32 Smart Home\nAutomation System', BOX1, 'white', 10)

# Stakeholders
stakeholders = [
    (0.2, 5.5, 'Home\nResident', BOX2),
    (4.1, 5.5, 'IoT Platform\n(Blynk Cloud)', BOX3),
    (8.0, 5.5, 'Educational\nInstitution', BOX4),
    (0.2, 0.5, 'Developer /\nMaintainer', BOX5),
    (8.0, 0.5, 'Physical\nAppliances', '#37474F'),
]
for sx, sy, txt, fc in stakeholders:
    box(ax, sx, sy, 2.2, 0.9, txt, fc, 'white', 9)

# Requirements boxes
reqs = [
    (1.5, 3.8, 'FR: 4-Ch Relay\nON/OFF Control', LITE, BLK),
    (1.5, 2.8, 'FR: TTP223\nTouch Sensors', LITE, BLK),
    (1.5, 1.8, 'FR: DHT22\nTemp & Humidity', LITE, BLK),
    (7.2, 3.8, 'FR: Blynk App\nRemote Control', LITE2, BLK),
    (7.2, 2.8, 'FR: I2C LCD\nLocal Display', LITE2, BLK),
    (7.2, 1.8, 'FR: Auto AC\nControl Logic', LITE2, BLK),
]
for rx, ry, txt, fc, tc in reqs:
    box(ax, rx, ry, 2.0, 0.7, txt, fc, tc, 8, False)
    # arrows to center
    cx = 3.8 if rx < 5 else 7.2
    ax.annotate('', xy=(cx, 3.4), xytext=(rx+1.0, ry+0.35),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=0.8))

# NFR bar at bottom
box(ax, 0.5, 0.1, 10, 0.4,
    'NFR: Latency <500ms  |  Accuracy ±0.5°C  |  24/7 Uptime  |  LCD Offline-capable  |  WPA2 + TLS Security',
    '#37474F', 'white', 8, False)

save(fig, 'step1_requirements.png')

# =============================================================================
# STEP 2 — Process Flow / State Machine
# =============================================================================
print('Step 2...')
fig, ax = plt.subplots(figsize=(8, 12), facecolor=BG)
ax.set_xlim(0, 8); ax.set_ylim(0, 12); ax.axis('off')
ax.set_title('Step 2 — Process Specification\nSystem State Machine & Flow',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

states = [
    (2.5, 10.5, 2.5, 0.8, 'START / POWER ON', '#37474F', 'white'),
    (2.5,  9.2, 2.5, 0.8, 'INIT: Relay OFF\nLCD Intro Screen', BOX1, 'white'),
    (2.5,  7.9, 2.5, 0.8, 'CONNECT: Wi-Fi +\nBlynk Cloud', BOX1, 'white'),
    (2.5,  6.6, 2.5, 0.8, 'SENSOR MODE\n(LCD: Temp / Hum)', BOX2, 'white'),
    (0.3,  5.0, 2.2, 0.8, 'TTP223 TOUCH\nDetected (rising edge)', BOX3, 'white'),
    (5.2,  5.0, 2.2, 0.8, 'BLYNK APP\nCommand Received', BOX4, 'white'),
    (2.5,  3.8, 2.5, 0.8, 'setRelay()\nToggle Appliance', BOX1, 'white'),
    (2.5,  2.6, 2.5, 0.8, 'LCD STATUS SCREEN\n(2s / 3s)', '#0277BD', 'white'),
    (2.5,  1.4, 2.5, 0.8, 'AUTO AC CHECK\nTemp Hysteresis', BOX2, 'white'),
    (2.5,  0.2, 2.5, 0.8, 'RETURN TO\nSENSOR MODE', '#546E7A', 'white'),
]
for sx, sy, sw, sh, txt, fc, tc in states:
    box(ax, sx, sy, sw, sh, txt, fc, tc, 9)

# Arrows down the main flow
pairs = [(3.75,10.5,3.75,10.0),(3.75,9.2,3.75,8.7),(3.75,7.9,3.75,7.4),
         (3.75,6.6,3.75,6.1), (3.75,4.6,3.75,4.1),(3.75,3.8,3.75,3.3),
         (3.75,2.6,3.75,2.1),(3.75,1.4,3.75,0.9)]
for x1,y1,x2,y2 in pairs:
    ax.annotate('', xy=(x2,y2), xytext=(x1,y1),
                arrowprops=dict(arrowstyle='->', color=BLK, lw=1.5))

# Side arrows
ax.annotate('', xy=(2.5,5.4), xytext=(1.4,5.4),
            arrowprops=dict(arrowstyle='->', color=BOX3, lw=1.2))
ax.annotate('', xy=(5.2,5.4), xytext=(5.0,5.4),
            arrowprops=dict(arrowstyle='->', color=BOX4, lw=1.2))
# back arrow
ax.annotate('', xy=(3.75,6.9), xytext=(7.5,6.9),
            arrowprops=dict(arrowstyle='->', color=LG, lw=1.0,
                           connectionstyle='arc3,rad=-0.3'))
ax.text(6.8, 7.0, 'Every 2s\n(BlynkTimer)', fontsize=7, color=LG, ha='center')

# DHT timer label
ax.text(4.4, 7.1, 'DHT22 read\nevery 2s', fontsize=7, color=GRAY)
ax.text(4.4, 5.5, 'debounce\n300ms', fontsize=7, color=GRAY)

save(fig, 'step2_process_flow.png')

# =============================================================================
# STEP 3 — UML Class Diagram
# =============================================================================
print('Step 3...')
fig, ax = plt.subplots(figsize=(14, 9), facecolor=BG)
ax.set_xlim(0, 14); ax.set_ylim(0, 9); ax.axis('off')
ax.set_title('Step 3 — Domain Model Specification (UML Class Diagram)\nESP32 Smart Home Automation System',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

def draw_uml(ax, x, y, w, cname, attrs, methods, hfc=BOX1):
    row_h = 0.28
    n_attr = len(attrs); n_meth = len(methods)
    h_hdr  = 0.45
    h_attr = n_attr * row_h + 0.1
    h_meth = n_meth * row_h + 0.1
    total  = h_hdr + h_attr + h_meth

    # Header
    p = FancyBboxPatch((x,y+h_attr+h_meth), w, h_hdr,
                        boxstyle='round,pad=0.01', facecolor=hfc, edgecolor=BLK, lw=1)
    ax.add_patch(p)
    ax.text(x+w/2, y+h_attr+h_meth+h_hdr/2, cname,
            ha='center', va='center', color='white', fontsize=9, fontweight='bold')

    # Attributes
    p2 = FancyBboxPatch((x,y+h_meth), w, h_attr,
                         boxstyle='round,pad=0.01', facecolor='#F5F9FF', edgecolor=BLK, lw=0.7)
    ax.add_patch(p2)
    for i, a in enumerate(attrs):
        ax.text(x+0.08, y+h_meth+h_attr - (i+0.6)*row_h - 0.02,
                f'+ {a}', fontsize=7, color=BLK, va='center', family='monospace')

    # Methods
    p3 = FancyBboxPatch((x,y), w, h_meth,
                          boxstyle='round,pad=0.01', facecolor='#FAFFFE', edgecolor=BLK, lw=0.7)
    ax.add_patch(p3)
    for i, m in enumerate(methods):
        ax.text(x+0.08, y+h_meth - (i+0.6)*row_h - 0.02,
                f'+ {m}', fontsize=7, color=BOX2, va='center', family='monospace')

    return x+w/2, y+total   # top center

classes = [
    (0.2, 4.5, 2.8, 'ESP32Controller',
     ['ssid: String','authToken: String','wifiStatus: bool'],
     ['connectWiFi(): void','loop(): void','syncVirtual(): void'], BOX1),
    (3.5, 6.0, 2.8, 'TTP223Sensor',
     ['pin: int','prevState: bool','debounceMs: int'],
     ['digitalRead(): bool','risingEdge(): bool','getPin(): int'], BOX3),
    (6.8, 6.0, 2.8, 'DHT22Sensor',
     ['pin: int=4','type: DHT22','interval: 2000ms'],
     ['readTemperature(): float','readHumidity(): float','isValid(): bool'], BOX2),
    (10.2, 6.0, 2.8, 'RelayModule',
     ['pin: int','activeLow: bool','state: bool'],
     ['setON(): void','setOFF(): void','toggle(): void'], '#37474F'),
    (0.2, 1.5, 2.8, 'LiquidCrystalI2C',
     ['addr: 0x27','cols: 16','rows: 2'],
     ['showIntro(): void','showSensor(): void','showStatus(): void'], BOX4),
    (3.5, 1.5, 2.8, 'BlynkClient',
     ['authToken: String','connected: bool'],
     ['virtualWrite(pin,val)','syncVirtual()','run(): void'], '#0277BD'),
    (6.8, 1.5, 2.8, 'SensorData',
     ['temperature: float','humidity: float','timestamp: ulong'],
     ['isValid(): bool','toString(): String'], BOX2),
    (10.2, 1.5, 2.8, 'ApplianceState',
     ['tvState: bool','acState: bool','lightState: bool','fanState: bool'],
     ['setRelay(pin,state)','autoControlAC(temp)'], BOX1),
]

centers = []
for cx, cy, cw, cn, ca, cm, hf in classes:
    tc, ty = draw_uml(ax, cx, cy, cw, cn, ca, cm, hf)
    centers.append((cx, cy, cw, cn))

# Relationship arrows
rels = [
    (1.6,4.5, 4.9,7.6, 'reads', '->', BOX3),
    (1.6,4.5, 8.2,7.6, 'reads', '->', BOX2),
    (1.6,4.5, 11.6,7.6, 'controls', '->', '#37474F'),
    (1.6,4.5, 1.6,3.1, 'drives', '->', BOX4),
    (1.6,4.5, 4.9,3.1, 'syncs via', '->', '#0277BD'),
    (8.2,1.5, 8.2,2.0, 'produces', '->', BOX2),
    (11.6,6.0, 11.6,3.1,'updates', '->', BOX1),
]
for x1,y1,x2,y2,lbl,style,color in rels:
    ax.annotate('', xy=(x2,y2), xytext=(x1,y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=1.0,
                               connectionstyle='arc3,rad=0.1'))
    mx,my=(x1+x2)/2,(y1+y2)/2
    ax.text(mx,my+0.1,lbl,fontsize=6.5,color=GRAY,ha='center',style='italic')

save(fig, 'step3_uml_class.png')

# =============================================================================
# STEP 4 — Information Model
# =============================================================================
print('Step 4...')
fig, ax = plt.subplots(figsize=(12, 7), facecolor=BG)
ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis('off')
ax.set_title('Step 4 — Information Model Specification\nData Entities, MQTT Topics & Payload Schema',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

# ESP32 Device block
box(ax, 0.3, 2.0, 2.8, 3.0, 'ESP32 Device\nSensor Data\n\ntemp: float\nhum: float\ntvState: bool\nacState: bool\nlightState: bool\nfanState: bool', BOX1, 'white', 8, False)

# MQTT Broker
box(ax, 4.5, 2.5, 3.0, 2.0,
    'Blynk Cloud\nMQTT Broker\n\nV1-V4: Relay state\nV5: Temperature\nV6: Humidity', BOX2, 'white', 8, False)

# Blynk App
box(ax, 9.0, 2.5, 2.5, 2.0,
    'Blynk Mobile App\n\n4 x Button widgets\nTemp Gauge (V5)\nHum Gauge (V6)', BOX4, 'white', 8, False)

# I2C LCD local
box(ax, 0.3, 0.3, 2.8, 1.3,
    'I2C LCD (local)\n\nRow0: Temp °C\nRow1: Hum %\nOR: Appliance status', BOX3, 'white', 8, False)

# Arrows and labels — publish
ax.annotate('', xy=(4.5,4.0), xytext=(3.1,4.0),
            arrowprops=dict(arrowstyle='->', color=BOX2, lw=1.5))
ax.text(3.8, 4.15, 'PUBLISH\nV5=Temp, V6=Hum', fontsize=7.5, color=BOX2, ha='center')

ax.annotate('', xy=(3.1,3.2), xytext=(4.5,3.2),
            arrowprops=dict(arrowstyle='->', color=BOX3, lw=1.5))
ax.text(3.8, 3.35, 'SYNC\nV1–V4 state', fontsize=7.5, color=BOX3, ha='center')

ax.annotate('', xy=(9.0,3.5), xytext=(7.5,3.5),
            arrowprops=dict(arrowstyle='->', color=BOX4, lw=1.5))
ax.text(8.2, 3.65, 'MQTT\npush', fontsize=7.5, color=BOX4, ha='center')

ax.annotate('', xy=(7.5,2.8), xytext=(9.0,2.8),
            arrowprops=dict(arrowstyle='->', color=BOX3, lw=1.5))
ax.text(8.2, 2.95, 'CMD\nV1-V4', fontsize=7.5, color=BOX3, ha='center')

# LCD arrow
ax.annotate('', xy=(1.7,1.6), xytext=(1.7,2.0),
            arrowprops=dict(arrowstyle='->', color=BOX3, lw=1.2))
ax.text(1.7, 1.75, 'I2C', fontsize=7, color=BOX3, ha='center')

# Payload schema box
box(ax, 0.3, 5.4, 5.5, 1.2,
    'Publish Payload (ESP32 → Blynk): virtualWrite(V5, temp_float)  |  virtualWrite(V6, hum_float)',
    LITE, BLK, 8, False)
box(ax, 6.0, 5.4, 5.5, 1.2,
    'Command Payload (Blynk → ESP32): BLYNK_WRITE(V1..V4) { param.asInt() == 1 }',
    LITE2, BLK, 8, False)

save(fig, 'step4_information_model.png')

# =============================================================================
# STEP 5 — Service Specification
# =============================================================================
print('Step 5...')
fig, ax = plt.subplots(figsize=(12, 7), facecolor=BG)
ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis('off')
ax.set_title('Step 5 — Service Specification\nFour Core Services & Execution Timeline',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

services = [
    (0.3, 4.8, 'Sensor Service\n(Device)', 'Trigger: BlynkTimer 2s\nInput: DHT22 GPIO4\nOutput: lastTemp, lastHum\nError: isnan() check', BOX2),
    (3.2, 4.8, 'Display Service\n(Device)', 'Trigger: After sensor read\nInput: lastTemp, lastHum\nOutput: I2C LCD update\nModes: INTRO/SENSOR/STATUS', BOX4),
    (6.1, 4.8, 'Cloud Sync Service\n(Network)', 'Trigger: Blynk.run()\nInput: relay states, sensor\nOutput: V1-V6 virtual pins\nError: BLYNK_CONNECTED sync', BOX1),
    (9.0, 4.8, 'Touch Service\n(Device)', 'Trigger: loop() poll\nInput: digitalRead() x4\nOutput: setRelay() calls\nEdge: rising-edge detect', BOX3),
]
for sx, sy, title, detail, fc in services:
    box(ax, sx, sy, 2.7, 0.6, title, fc, 'white', 9)
    box(ax, sx, sy-1.8, 2.7, 1.7, detail, LITE if fc != BOX3 else LITE3, BLK, 8, False)
    ax.annotate('', xy=(sx+1.35, sy-0.1), xytext=(sx+1.35, sy-0.1),
                arrowprops=dict(arrowstyle='->', color=fc, lw=1))

# Timeline
ax.axhline(y=2.2, xmin=0.02, xmax=0.98, color='#CCCCCC', lw=1.5)
ax.text(0.1, 2.35, 'Time →', fontsize=8, color=LG)

tl_events = [
    (0.5,  2.2, '0ms\nBoot', BOX1),
    (2.0,  2.2, '3000ms\nIntro ends', BOX4),
    (3.5,  2.2, '2000ms\nDHT read', BOX2),
    (5.5,  2.2, '2000ms\nnext read', BOX2),
    (7.0,  2.2, 'On touch\nsetRelay', BOX3),
    (9.0,  2.2, 'Continuous\nBlynk.run()', BOX1),
    (11.0, 2.2, '...loop()\nrepeats', '#546E7A'),
]
for tx, ty, lbl, fc in tl_events:
    ax.plot(tx, ty, 'o', color=fc, markersize=8, zorder=5)
    ax.text(tx, ty-0.35, lbl, ha='center', fontsize=7, color=fc)

# Auto-AC special
box(ax, 0.3, 0.2, 11.2, 0.8,
    'Auto-AC Service: Edge Logic on ESP32  |  Temp > 30°C → AC ON  |  Temp < 25°C → AC OFF  |  5°C hysteresis gap — no relay chattering',
    '#37474F', 'white', 8.5, False)

save(fig, 'step5_services.png')

# =============================================================================
# STEP 6 — IoT Level Specification
# =============================================================================
print('Step 6...')
fig, ax = plt.subplots(figsize=(12, 7), facecolor=BG)
ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis('off')
ax.set_title('Step 6 — IoT Level Specification\nBahga & Madisetti Level 2 Classification',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

levels = [
    (0.3, 5.5, 11.2, 0.9, 'LEVEL 3 — Application Layer: Blynk Mobile App (iOS/Android) | Remote monitoring | 4 appliance controls | Sensor gauges', '#4A148C', 'white'),
    (0.3, 4.4, 11.2, 0.9, 'LEVEL 2 — Network & Cloud: Wi-Fi 802.11n | Blynk IoT Cloud | MQTT/TLS | Virtual Pins V1–V6 | State sync on reconnect', BOX1, 'white'),
    (0.3, 3.3, 11.2, 0.9, 'LEVEL 1b — Local Bus: I2C @ 100kHz | PCF8574 LCD backpack | 16x2 HD44780 display | 3 modes: INTRO / SENSOR / STATUS', BOX2, 'white'),
    (0.3, 2.2, 11.2, 0.9, 'LEVEL 1a — Device Layer: ESP32 DevKit v1 | DHT22 | 4-Ch Relay | 4x TTP223 Touch | Active-LOW relay logic', '#37474F', 'white'),
    (0.3, 1.1, 11.2, 0.9, 'LEVEL 0 — Physical Entity: Television | Air Conditioner | Light | Fan (mains-powered appliances)', '#BF360C', 'white'),
]
for lx, ly, lw, lh, txt, fc, tc in levels:
    box(ax, lx, ly, lw, lh, txt, fc, tc, 9, False)

# Why Level 2 annotation
ax.text(0.3, 0.5,
        'Classification Rationale: This system qualifies as IoT Level 2 — '
        'local device processing (edge auto-AC logic, LCD state machine) '
        'PLUS cloud integration (Blynk MQTT for remote control and monitoring).',
        fontsize=8, color=GRAY, style='italic', wrap=True)

save(fig, 'step6_iot_level.png')

# =============================================================================
# STEP 7 — Functional View
# =============================================================================
print('Step 7...')
fig, ax = plt.subplots(figsize=(13, 8), facecolor=BG)
ax.set_xlim(0, 13); ax.set_ylim(0, 8); ax.axis('off')
ax.set_title('Step 7 — Functional View Specification\nComponent Interaction & Data Flow',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

# Sensing layer
ax.text(1.2, 7.5, 'SENSING LAYER', fontsize=9, fontweight='bold', color=BOX2, ha='center')
box(ax, 0.2, 6.4, 2.0, 0.8, 'DHT22\nSensor', BOX2, 'white', 8)
box(ax, 0.2, 5.4, 2.0, 0.8, 'TTP223\nx4 Modules', BOX3, 'white', 8)

# Processing layer
ax.text(5.0, 7.5, 'PROCESSING LAYER (ESP32 Firmware)', fontsize=9, fontweight='bold', color=BOX1, ha='center')
box(ax, 3.2, 6.4, 3.6, 0.8, 'readDHT()\nautoControlAC()', BOX1, 'white', 8)
box(ax, 3.2, 5.3, 3.6, 0.8, 'handleTouch()\nrisingEdge+debounce', BOX3, 'white', 8)
box(ax, 3.2, 4.2, 3.6, 0.8, 'setRelay(pin,state,vPin,name)\n[central state function]', '#37474F', 'white', 8)
box(ax, 3.2, 3.1, 3.6, 0.8, 'updateLcdStateMachine()\ntriggerStatusScreen()', BOX4, 'white', 8)
box(ax, 3.2, 2.0, 3.6, 0.8, 'BLYNK_WRITE(V1–V4)\nBLYNK_CONNECTED()', BOX1, 'white', 8)

# Output layer
ax.text(9.5, 7.5, 'OUTPUT LAYER', fontsize=9, fontweight='bold', color=BOX4, ha='center')
box(ax, 7.5, 6.4, 2.5, 0.8, '4-Ch Relay\nModule', '#37474F', 'white', 8)
box(ax, 7.5, 5.3, 2.5, 0.8, 'I2C LCD\n16x2 Display', BOX4, 'white', 8)
box(ax, 7.5, 4.2, 2.5, 0.8, 'Blynk V5/V6\n(Temp/Hum)', BOX2, 'white', 8)

# Cloud / App layer
ax.text(11.5, 7.5, 'CLOUD', fontsize=9, fontweight='bold', color=BOX1, ha='center')
box(ax, 10.3, 5.8, 2.4, 1.8, 'Blynk IoT\nCloud\n\nMQTT/TLS\nV1–V6', BOX1, 'white', 8)

# Arrows sensing → processing
arrow(ax, 2.2,6.8, 3.2,6.8, BOX2, 1.2, '->', 'temp,hum')
arrow(ax, 2.2,5.8, 3.2,5.7, BOX3, 1.2, '->', 'HIGH/LOW')

# Processing internal
arrow(ax, 5.0,6.4, 5.0,5.7, BOX1, 1.0)
arrow(ax, 5.0,5.3, 5.0,4.6, BOX3, 1.0)
arrow(ax, 5.0,4.2, 5.0,3.5, '#37474F', 1.0)
arrow(ax, 5.0,3.1, 5.0,2.4, BOX4, 1.0)

# Processing → output
arrow(ax, 6.8,4.6, 7.5,6.8, '#37474F', 1.2)
arrow(ax, 6.8,3.5, 7.5,5.7, BOX4, 1.2)
arrow(ax, 6.8,6.4, 7.5,4.6, BOX2, 1.2)

# Blynk bidirectional
ax.annotate('', xy=(10.3,6.0), xytext=(8.8,6.0),
            arrowprops=dict(arrowstyle='<->', color=BOX1, lw=1.5))

# Appliances
ax.text(0.3, 0.5, 'TV', fontsize=8, ha='center', color=BLK,
        bbox=dict(boxstyle='round', facecolor=LITE3, edgecolor=BOX3))
ax.text(2.3, 0.5, 'AC', fontsize=8, ha='center', color=BLK,
        bbox=dict(boxstyle='round', facecolor=LITE3, edgecolor=BOX3))
ax.text(4.3, 0.5, 'Light', fontsize=8, ha='center', color=BLK,
        bbox=dict(boxstyle='round', facecolor=LITE3, edgecolor=BOX3))
ax.text(6.3, 0.5, 'Fan', fontsize=8, ha='center', color=BLK,
        bbox=dict(boxstyle='round', facecolor=LITE3, edgecolor=BOX3))
ax.annotate('', xy=(3.5,1.0), xytext=(8.0,6.4),
            arrowprops=dict(arrowstyle='->', color='#37474F', lw=1.0,
                           connectionstyle='arc3,rad=0.4'))
ax.text(6.0, 1.2, 'relay energises', fontsize=7, color=LG)

save(fig, 'step7_functional_view.png')

# =============================================================================
# STEP 8 — Operational / Network Topology
# =============================================================================
print('Step 8...')
fig, ax = plt.subplots(figsize=(12, 8), facecolor=BG)
ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis('off')
ax.set_title('Step 8 — Operational View Specification\nDeployment Network Topology & Protocol Stack',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

# Physical box
p = FancyBboxPatch((0.2,3.5),3.5,4.0,boxstyle='round,pad=0.05',
                    facecolor=LITE, edgecolor=BOX1, lw=1.5, linestyle='--')
ax.add_patch(p)
ax.text(1.95,7.3,'Physical Node (Home)',fontsize=8,ha='center',color=BOX1,fontweight='bold')

box(ax, 0.4, 5.8, 3.1, 1.2, 'ESP32 DevKit v1\nWi-Fi STA Mode\n240MHz | 4MB Flash', BOX1, 'white', 8)
box(ax, 0.4, 4.4, 1.3, 1.0, 'DHT22\nGPIO 4', BOX2, 'white', 7)
box(ax, 1.9, 4.4, 1.3, 1.0, '4-Ch Relay\nGPIO 12,14\n26,27', '#37474F', 'white', 7)
box(ax, 0.4, 3.6, 1.3, 0.65,'TTP223 x4\nGPIO 13,15\n32,33', BOX3, 'white', 7)
box(ax, 1.9, 3.6, 1.3, 0.65,'I2C LCD\nGPIO 21,22\n0x27', BOX4, 'white', 7)

# Router
box(ax, 4.5, 5.5, 2.5, 1.0, 'Home Wi-Fi Router\n802.11n 2.4GHz\nWPA2-PSK', '#37474F', 'white', 8)
arrow(ax, 3.5,6.4, 4.5,6.0, BOX1, 1.5, '->', 'SSID+WPA2')

# Internet cloud
circle = plt.Circle((8.5, 6.0), 1.2, color=LITE2, ec=BOX2, lw=1.5)
ax.add_patch(circle)
ax.text(8.5, 6.0, 'Internet\nCloud', ha='center', va='center', fontsize=9, color=BOX2, fontweight='bold')
arrow(ax, 7.0,6.0, 7.3,6.0, BOX2, 1.5, '->', 'TCP/IP')

# Blynk cloud
box(ax, 9.8, 5.2, 2.0, 1.6, 'Blynk IoT\nCloud\nblynk.cloud\nMQTT/TLS:443', BOX1, 'white', 8)
arrow(ax, 9.7,6.0, 9.8,6.0, BOX1, 1.5)

# Mobile App
box(ax, 9.8, 3.4, 2.0, 1.5, 'Blynk Mobile App\niOS / Android\nV1-V4 buttons\nV5,V6 gauges', BOX4, 'white', 7.5)
arrow(ax, 10.8,5.2, 10.8,4.9, BOX4, 1.2, '<->', 'HTTPS')

# Protocol stack table
headers = ['OSI Layer','Protocol','Detail']
rows = [['Physical (L1)','GPIO 3.3V + USB 5V','TTP223, DHT22, Relay, LCD'],
        ['Data Link (L2)','Wi-Fi 802.11n WPA2','AES-CCMP, 2.4GHz'],
        ['Network (L3)','IPv4 DHCP','Dynamic IP from router'],
        ['Transport (L4)','TCP','Reliable to Blynk cloud'],
        ['Application (L7)','Blynk MQTT / TLS 1.2','V1-V6 virtual pins']]
col_w = [2.2, 2.2, 3.0]
tx0 = 0.2; ty0 = 3.0
for ci, hdr in enumerate(headers):
    box(ax, tx0+sum(col_w[:ci]), ty0, col_w[ci], 0.4, hdr, BOX1, 'white', 7.5)
for ri, row in enumerate(rows):
    fc = LITE if ri%2==0 else 'white'
    for ci, cell in enumerate(row):
        box(ax, tx0+sum(col_w[:ci]), ty0-0.35*(ri+1), col_w[ci], 0.32, cell, fc, BLK, 7, False)

save(fig, 'step8_operational_view.png')

# =============================================================================
# STEP 9 — Device and Component Integration
# =============================================================================
print('Step 9...')
fig, ax = plt.subplots(figsize=(13, 9), facecolor=BG)
ax.set_xlim(0, 13); ax.set_ylim(0, 9); ax.axis('off')
ax.set_title('Step 9 — Device & Component Integration\nHardware Wiring, Pin Connections & Library Stack',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

# ESP32 center
box(ax, 4.5, 3.5, 4.0, 2.5,
    'ESP32 DevKit v1\n\nSDA=GPIO21  SCL=GPIO22\nGPIO4 (DHT22 DATA)\nGPIO26,27,14,12 (Relay)\nGPIO13,15,32,33 (TTP223)\n3.3V, 5V, GND', BOX1, 'white', 8, False)

# DHT22
box(ax, 0.2, 7.0, 2.5, 1.5, 'DHT22 Sensor\nAM2302\n\nVCC → 3.3V\nGND → GND\nDATA → GPIO4\n(+10kΩ pull-up)', BOX2, 'white', 7.5, False)
ax.annotate('', xy=(4.5,4.8), xytext=(2.7,7.3),
            arrowprops=dict(arrowstyle='->', color=BOX2, lw=1.5))
ax.text(3.3,6.3,'1-Wire\nGPIO4',fontsize=7,color=BOX2,ha='center')

# 4-Ch Relay
box(ax, 10.2, 7.0, 2.5, 1.5, '4-Ch Relay Module\nActive-LOW\n\nIN1→GPIO26 (TV)\nIN2→GPIO27 (AC)\nIN3→GPIO14 (Light)\nIN4→GPIO12 (Fan)', '#37474F', 'white', 7.5, False)
ax.annotate('', xy=(8.5,4.8), xytext=(10.4,7.3),
            arrowprops=dict(arrowstyle='->', color='#37474F', lw=1.5))
ax.text(9.6,6.3,'GPIO\n12,14,26,27',fontsize=7,color='#37474F',ha='center')

# TTP223 x4
ttp_pos = [(0.2, 4.5), (0.2, 3.2), (0.2, 1.9), (0.2, 0.6)]
ttp_names = ['TTP223 #1 (TV)\nI/O→GPIO13', 'TTP223 #2 (AC)\nI/O→GPIO15',
             'TTP223 #3 (Light)\nI/O→GPIO32', 'TTP223 #4 (Fan)\nI/O→GPIO33']
for (tx,ty), tn in zip(ttp_pos, ttp_names):
    box(ax, tx, ty, 2.3, 0.95, f'{tn}\nVCC→3.3V | GND→GND', BOX3, 'white', 7, False)
    ax.annotate('', xy=(4.5,4.5), xytext=(2.5,ty+0.5),
                arrowprops=dict(arrowstyle='->', color=BOX3, lw=1.0))

# LCD
box(ax, 10.2, 4.2, 2.5, 1.8, 'I2C LCD 16x2\nPCF8574 Backpack\n\nVCC→5V\nGND→GND\nSDA→GPIO21\nSCL→GPIO22\nAddr: 0x27', BOX4, 'white', 7.5, False)
ax.annotate('', xy=(8.5,4.2), xytext=(10.2,4.8),
            arrowprops=dict(arrowstyle='->', color=BOX4, lw=1.5))
ax.text(9.4,4.6,'I2C\nGPIO21,22',fontsize=7,color=BOX4,ha='center')

# Appliances
apps = [(10.2,2.4,'Television\n(Mains AC)','#455A64'),
        (10.2,1.4,'Air Cond.\n(Mains AC)','#455A64'),
        (10.2,0.4,'Light\n(Mains AC)','#455A64')]
for ax2,ay2,aname,afc in apps:
    box(ax, ax2, ay2, 2.5, 0.75, aname, afc, 'white', 7.5, False)

ax.annotate('', xy=(10.2,7.2), xytext=(10.2,2.8),
            arrowprops=dict(arrowstyle='->', color='#455A64', lw=1.0))
ax.text(12.5,5.0,'Relay\nNO/COM\nMains',fontsize=7,color='#455A64',ha='center')

# Library stack at bottom
lib_boxes = ['Wire.h\n(built-in)', 'WiFi.h\n(built-in)',
             'BlynkSimpleEsp32.h', 'DHT.h\n(Adafruit)',
             'LiquidCrystal_I2C.h\n(de Brabander)']
for i, lib in enumerate(lib_boxes):
    fc = [BOX4, BOX1, BOX1, BOX2, BOX4][i]
    box(ax, 0.2+i*2.5, 0.05, 2.3, 0.55, lib, fc, 'white', 7.5, False)

save(fig, 'step9_integration.png')

# =============================================================================
# STEP 10 — Application Architecture
# =============================================================================
print('Step 10...')
fig, ax = plt.subplots(figsize=(13, 8), facecolor=BG)
ax.set_xlim(0, 13); ax.set_ylim(0, 8); ax.axis('off')
ax.set_title('Step 10 — Application Development\nFirmware Architecture & Blynk Dashboard Configuration',
             fontsize=13, fontweight='bold', color=BLK, pad=12)

# Firmware sections
fw_sections = [
    (0.2, 6.0, 2.5, 1.5, 'CONFIGURATION\n\n#define BLYNK_TOKEN\nssid / password\nPin #defines\nThresholds', BOX1),
    (3.0, 6.0, 2.5, 1.5, 'LCD FUNCTIONS\n\nshowIntroScreen()\nshowSensorScreen()\ntriggerStatus()\nupdateStateMachine()', BOX4),
    (5.8, 6.0, 2.5, 1.5, 'SENSOR & RELAY\n\nreadDHT()\nautoControlAC()\nsetRelay()\nBLYNK_WRITE(Vx)', BOX2),
    (8.6, 6.0, 2.5, 1.5, 'TOUCH HANDLER\n\ndigitalRead() x4\nrisingEdge detect\ndebounce 300ms\nprevTouch[] state', BOX3),
    (11.2, 6.0, 1.6, 1.5, 'MAIN\n\nsetup()\nloop():\n Blynk.run\n timer.run\n handleTouch\n updateLCD', '#37474F'),
]
for fx, fy, fw, fh, txt, fc in fw_sections:
    box(ax, fx, fy, fw, fh, txt, fc, 'white', 7.5, False)

# Flow arrows
for i in range(len(fw_sections)-1):
    x1 = fw_sections[i][0] + fw_sections[i][2]
    x2 = fw_sections[i+1][0]
    y  = 6.75
    ax.annotate('', xy=(x2,y), xytext=(x1,y),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=1.2))

# loop() box
box(ax, 0.2, 4.5, 12.6, 1.2,
    'loop():   Blynk.run()  →  timer.run()  →  handleTouch()  →  updateLcdStateMachine()',
    '#37474F', 'white', 9.5, False)

# Blynk dashboard config
ax.text(0.2, 4.0, 'Blynk Dashboard Configuration:', fontsize=9, fontweight='bold', color=BOX1)
widgets = [
    ('V1 — Television','Button Switch','0=OFF 1=ON'),
    ('V2 — Air Cond.', 'Button Switch','0=OFF 1=ON'),
    ('V3 — Light',     'Button Switch','0=OFF 1=ON'),
    ('V4 — Fan',       'Button Switch','0=OFF 1=ON'),
    ('V5 — Temp °C',   'Gauge/Label',  '0–50 Range'),
    ('V6 — Humidity %','Gauge/Label',  '0–100 Range'),
]
for i, (vp, wt, rng) in enumerate(widgets):
    col = i % 3; row = i // 3
    x = 0.2 + col * 4.2; y = 2.8 - row * 1.1
    fc = BOX1 if '°C' in vp or '%' in vp else BOX2
    box(ax, x, y, 4.0, 0.9, f'{vp}\nType: {wt} | Range: {rng}', fc, 'white', 7.5, False)

# Upload steps
ax.text(0.2, 0.8, 'Arduino IDE Upload:', fontsize=8, fontweight='bold', color=BLK)
steps_text = ('1. Install ESP32 Arduino Core  2. Install Blynk + DHT + LiquidCrystal_I2C libraries  '
              '3. Set BLYNK_TEMPLATE_ID + AUTH_TOKEN  4. Select Board: ESP32 Dev Module  '
              '5. Upload → Open Serial Monitor 115200 baud')
ax.text(0.2, 0.4, steps_text, fontsize=7.5, color=GRAY, wrap=True)

save(fig, 'step10_application.png')

print('\nAll diagrams generated successfully!')
