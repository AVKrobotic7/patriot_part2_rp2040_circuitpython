# 🛡️🚀 PATRIOT (Part 2) — Vector Air-Defense Arcade & Racing Prototype for RP2040-Zero (OLED 128×32)

**Author:**  (**AVKROBOTICS**)  
**Date:** March 30, 2024 | Kyiv, Ukraine  
**Platform:** Waveshare **RP2040-Zero** (Dual-Core Arm Cortex-M0+ @ 133 MHz, 264 KB SRAM, 2 MB Flash) + **OLED 128×32** (SSD1306 I2C) + Piezo Buzzer & Tactile Controls

---

## 📸 Schematic & Assembled Hardware Preview

| Full Electrical Schematic (`RP2040-Zero` + `OLED 128×32` + Controls + Buzzer) | Assembled Prototype (`70×90 mm` Perfboard with Acrylic Shield) |
| :---: | :---: |
| ![PATRIOT Part 2 Schematic](docs/patriot2_schematic.png) | ![Assembled Hardware Board](docs/patriot2_board.png) |
| Scene 1: A missile is coming in; it must be shot down. | Scene 2: obstacle-course car race | 
| :---: | :---: | 
| ![Gameplay Screen 1](docs/console_demo1.png) | ![Gameplay Screen 2](docs/console_demo2.png) |
---

## 📖 Project Overview

**PATRIOT (Part 2)** expands the **RP2040-Zero** graphics platform into a complete playable air-defense arcade game and hardware console built on a **70×90 mm perfboard** mounted to an **acrylic base** with a transparent **acrylic protective shield** over the OLED screen.

To conserve SRAM and maximize frame rate over the I2C bus on the tiny `128×32` monochrome OLED, the game uses **CircuitPython `displayio` vector polygons** (`adafruit_display_shapes.polygon.Polygon`) instead of heavy full-screen bitmaps.

### 🎮 Gameplay Scenario (`main.py = rename the filename of the first game raicing.py// and the filename of the second game star3_41.py`)
1. **Splash Screen:** Clears the display (`group.pop()`) and renders the title **`"PETRIOT"`** for 3 seconds.
2. **City Skyline & Incoming Threats:**
   * Renders a multi-segment city skyline (`town`, `town2`, `town3`) along the bottom of the screen using overlapping `TOWN_POINTS` vector polygons.
   * A missile (`star`) and three Shahed drones (`stur`, `stur1`, `stur2`) fly from left to right across the screen with randomized vertical turbulence (`random.randint`).
3. **Player Interception & Explosion:**
   * The player moves the **Patriot interceptor sight** (a `3×3` white square on the right edge of the display) vertically using the **`UP`** and **`DOWN`** tactile buttons.
   * When the interceptor aligns with the incoming target (`SQUARE_X_START - 5 <= i`), a black mask clears the target area, the missile/drones are removed, and a **5-point pixel debris explosion** (`create_dot`) scatters outward before displaying **`"ГЕРОЯМ СЛАВА!"`** and restarting the round.

---

## 🛠️ Hardware Specifications & Wiring Schematic

The prototype is powered via **USB Type-C** and integrates five **4.7 kΩ (0.25 W)** pull-up resistors (`R1`–`R5`), three **4-pin (6×6×5 mm)** tactile buttons (`UP`, `OK`, `DOWN`), a piezo sounder (`SG1`), and the `128×32` OLED module:

| Peripheral / Component | Signal / Pin | RP2040-Zero Pin | Circuit Notes |
| :--- | :--- | :--- | :--- |
| **OLED 128×32 (Pin 1)** | **SDA** | **`GP8`** (`I2C0 SDA`) | External pull-up resistor **`R2 = 4.7 kΩ`** to `VCC` |
| **OLED 128×32 (Pin 2)** | **SCK (SCL)** | **`GP9`** (`I2C0 SCL`) | External pull-up resistor **`R1 = 4.7 kΩ`** to `VCC` |
| **OLED 128×32 (Pin 3)** | **VCC** | **`5V`** | Power supply for OLED module |
| **OLED 128×32 (Pin 4)** | **GND** | **`GND`** | Common ground |
| **OLED Reset** | **RST** | **`GP10`** | Configured via `oled_reset = board.GP10` in software |
| **Piezo Buzzer (`SG1`)** | **F/BC35 (`+` / `-`)** | **`GP14`** & **`GND`** | Driven via GPIO bit-banging or `pwmio.PWMOut` |
| **Button `UP`** | Active-Low Switch | **`GP29`** | External **`R3 = 4.7 kΩ`** pull-up + internal `Pull.UP` |
| **Button `OK`** | Active-Low Switch | **`GP28`** | External **`R4 = 4.7 kΩ`** pull-up + internal `Pull.UP` |
| **Button `DOWN`** | Active-Low Switch | **`GP27`** | External **`R5 = 4.7 kΩ`** pull-up + internal `Pull.UP` |

---
## 📊 System Architecture & Game Loop Diagram

### 1. Hardware Block Diagram (`RP2040-Zero` Connections)

```mermaid
flowchart LR
    USB[USB Type-C 5V / Data] --> MCU[Waveshare RP2040-Zero<br/>Dual-Core M0+ @ 133 MHz]
    MCU -- "I2C0: GP8 (SDA), GP9 (SCL)<br/>+ 4.7k Pull-ups & GP10 (RST)" --> OLED[OLED 128x32<br/>SSD1306 Display]
    BTN_UP[Button UP<br/>GP29 + 4.7k Pull-up] --> MCU
    BTN_OK[Button OK<br/>GP28 + 4.7k Pull-up] --> MCU
    BTN_DN[Button DOWN<br/>GP27 + 4.7k Pull-up] --> MCU
    MCU -- "GP14 (PWM / Bit-Bang)" --> BUZ[Piezo Buzzer SG1<br/>F/BC35]
```

### 2. Gameplay State Machine (`main.py`)

```mermaid
flowchart TD
    START([Power On / Boot main.py]) --> INIT[Init I2C0 0x3C, displayio Group,<br/>Buttons GP27-GP29 & Buzzer GP14]
    INIT --> SPLASH[Display 'PETRIOT' Splash Screen<br/>3 Seconds]
    SPLASH --> SPAWN[Spawn City Skyline 3x TOWN_POINTS,<br/>Missile, 3x Drones & Patriot Sight]
    SPAWN --> MOVE[Move Missile & Drones Left-to-Right<br/>with Random Y Turbulence]
    MOVE --> SOUND[Play Buzzer Pulse Sequence on GP14]
    SOUND --> INPUT{Read UP / DOWN<br/>Buttons GP29 / GP27}
    INPUT -- "UP / DOWN" --> AIM[Move Patriot Sight Vertically]
    INPUT -- "None" --> HIT{Target Reached<br/>Interceptor Zone?}
    AIM --> HIT
    HIT -- "No (i < 115)" --> MOVE
    HIT -- "Yes (i >= 115)" --> BOOM[Mask Target & Scatter 10 Explosion Pixels<br/>0.5 Seconds]
    BOOM --> WIN[Clear Polygons & Display<br/>'ГЕРОЯМ СЛАВА!' 3 Seconds]
    WIN --> SPLASH
```


## 🔍 Software Architecture & Technical Breakdown

### 1. Vector Graphics Engine (`displayio` Groups & Polygons)
* **Memory-Efficient Polygons:** Instead of storing separate trajectories and bitmaps for every enemy, all three Shahed drones share the same `STAR_POINTS2` polygon template and differ only by coordinate offsets (`i+8`, `i+2`, `i-3`). Similarly, the city skyline reuses `TOWN_POINTS` at three X-positions to form a varied urban silhouette.
* **Layer Management:** Objects are dynamically added (`group.append()`) and removed (`group.remove()` / `group.pop()`) on a single root `displayio.Group` (see [Adafruit DisplayIO Library Overview](https://adafruit.com "Adafruit DisplayIO Overview")).
* **Language Optimization:** In-game UI labels use English (`"PETRIOT"`) for fast rendering, reserving Cyrillic bitmap font loading (`fonts/icl8x8u.bdf`) for the final **`"ГЕРОЯМ СЛАВА!"`** victory screen to avoid frame-rate drops during active gameplay.

### 2. Three Audio Synthesis Implementations (`play_sequence`, `bombe1.py`, `bombe6.py`)
The repository explores three different ways to generate explosion and engine sound effects on the RP2040:
1. **GPIO Bit-Bang Pulse Train (`main.py` → `play_sequence()`):** Toggles `GP14` directly from a binary bitstring (`"101100111100..."`) with `1 ms` steps for low-overhead buzzer clicks.
2. **Hardware PWM Tone Generator (`bombe1.py`):** Uses `pwmio.PWMOut(board.GP14, frequency=1000, duty_cycle=32768)` to produce clean 50% duty-cycle square-wave bursts.
3. **WAV Audio Playback (`bombe6.py`):** Uses `audiopwmio.PWMAudioOut(board.GP3)` and `audiocore.WaveFile` to play recorded explosion audio (`lib/battle-beat-explosion_174bpm_C_minor.wav`), which can also be routed via **I2S** to external DAC modules such as **UDA1334A** or **PCM5102**.

### 3. Bonus Arcade Prototype (`Racing.py`)
* Also included in the documentation is **`Racing.py`**—a top-down highway racing prototype featuring a scrolling road (`road_offset`), roadside buildings (`home`–`home4`), a dotted center line, a player car with 4 wheels (`car_body`, `wheel1`–`wheel4`) controlled via `GP29` (`UP`) and `GP27` (`DOWN`), and a 5-particle debris crash handler (`handle_collision()`).

---
## 🔍 Detailed Code Analysis (`main.py`, `Racing.py` & PWM Audio)

### 1. Air-Defense Game Engine (`main.py`)
* **Display & Bus Initialization:**
  * Releases residual display buses (`displayio.release_displays()`) and initializes hardware **`I2C0`** on **`GP9` (SCL)** and **`GP8` (SDA)** with OLED reset on **`GP10`** and device address **`0x3C`**.
  * Allocates a 1-bit `128×32` `displayio.Bitmap` and a root `displayio.Group()` container to layer vector shapes without consuming full-frame RAM buffers.
* **Vector Polygon Architecture (`Polygon` Templates):**
  * **`STAR_POINTS` (17 vertices):** Defines the incoming missile sprite (`star`).
  * **`STAR_POINTS2` (8 vertices):** Shared template instanced three times (`stur`, `stur1`, `stur2`) with horizontal offsets (`i+8`, `i+2`, `i-3`) and independent random vertical jitter (`random.randint`) to simulate a drone swarm without duplicating geometry arrays.
  * **`TOWN_POINTS` (55 vertices):** Shared urban skyline polygon instanced three times (`town`, `town2`, `town3`) across the lower edge (`Y = STAR_Y + 7`).
* **Tactile Input & Interception Logic:**
  * Configures **`GP29` (`UP`)**, **`GP27` (`DOWN`)**, and **`GP28` (`OK`)** with internal pull-ups (`digitalio.Pull.UP`).
  * Moves the `3×3` Patriot interceptor sight (`square` at `X = 120`) vertically via `move_square_up()` and `move_square_down()`.
  * **Interception & Explosion:** When the threat reaches the defense perimeter (`SQUARE_X_START - 5 <= i`), `create_square_black()` masks the impact zone (`30×35` rect) and spawns **10 scatter pixels** (`dot` and `dot2` via `create_dot()`) for `0.5 s` before removing all active polygons (`group.remove()`) and rendering the Cyrillic victory banner **`"ГЕРОЯМ СЛАВА!"`** using `fonts/icl8x8u.bdf`.
* **Important Technical Note on Button Polarity & Color Constants:**
  * Because buttons are wired with `Pull.UP` to `GND` (active-low), `if button_up.value:` evaluates `True` when the button is **released** rather than pressed (`if not button_up.value:` is needed for active-low trigger).
  * On a 1-bit monochrome SSD1306 display, any non-zero RGB hex value (`0xFF0000` or `0xFFFFFF`) maps to pixel `ON` (white/blue), while `0x000000` maps to `OFF` (black).

---

### 2. Top-Down Racing Prototype (`Racing.py`)
* **Scene Composition (`main_group`):**
  * Renders the `"RACING CAR"` splash banner for `3 s`, then builds a multi-layer `displayio.Group` containing the road surface (`road`), five scrolling roadside buildings (`home`–`home4`), a dashed center lane divider (`create_dotted_line()`), and a composite 5-rectangle player vehicle (`car_body` + `wheel1`–`wheel4`).
* **Scrolling & Vehicle Physics:**
  * Advances `road_offset = (road_offset + 1) % SCREEN_WIDTH` on each `50 ms` frame (`20 FPS` target) and shifts building `X` coordinates relative to `road_offset`.
  * `move_car_up()` and `move_car_down()` synchronize the `Y` coordinates of `car_body` and all four wheels (`car_y - 1` and `car_y + 6`) simultaneously.
  * **Edge Crash Handler (`handle_collision()`):** Detects road boundary contact (`car_y <= 0` or `car_y + 8 >= SCREEN_HEIGHT`), removes the car and wheel primitives from `main_group`, scatters 5 debris pixels (`debris`), pauses `2 s`, and respawns the vehicle.

---

### 3. Audio Subsystems (`play_sequence` vs. PWM WAV Playback)
* **GPIO Bit-Bang Buzzer (`play_sequence()` in `main.py` & `Racing.py`):**
  * Dynamically configures **`GP14`** as a digital output, clocks out a 34-bit binary pulse pattern (`"101100111100..."`) at `1 ms` intervals (`~500 Hz` square-wave bursts), and de-initializes the pin (`gpio_pin.deinit()`) afterward to prevent DC current draw through the piezo element.
* **Hardware PWM WAV Player (`audiopwmio` + `audiocore`):**
  * Loads a raw PCM `.wav` sample (`lib/battle-beat-explosion_174bpm_C_minor.wav`) into RAM (`pcm_data = f.read()`), initializes hardware PWM audio on **`GP14`** (`audiopwmio.PWMAudioOut(board.GP14)`), and streams the `audiocore.WaveFile` asynchronously while polling `audio_pwm.playing`.
  * **RAM Trade-Off Note:** Reading the entire `.wav` file into RAM via `f.read()` works well for short explosion clips on the RP2040's `264 KB` SRAM, whereas streaming directly from an open file handle (`WaveFile(file_obj)`) saves heap memory for larger soundtracks.



## 🚀 Future Expansion Ideas

* [ ] Add a startup game-selection menu allowing the player to choose between **PATRIOT Air Defense** and **RACING** using the `UP`/`DOWN`/`OK` buttons.
* [ ] Enable 2-axis (`X`/`Y`) Patriot sight movement and manual missile launch using the **`OK` (`GP28`)** button.
* [ ] Route WAV audio output over **I2S** to a **PCM5102** DAC + amplifier for full explosion and voice sound effects.

---

## 📜 License & Credits

Developed by **Oleksii Volodymyrovych Kravchenko (AVKROBOTICS)** — Kyiv, Ukraine, March 2024.
