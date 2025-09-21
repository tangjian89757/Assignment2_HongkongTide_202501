# 📄 Project Report: Tide Boat Animation

## 🧭 Project Overview

This project visualizes real tidal data as a dynamic ocean scene. A boat floats atop animated waves whose height and color change over time, driven by actual tide measurements and natural light conditions. The goal is to transform scientific data into a poetic and immersive visual experience.

---

## 🎨 Art or Design?

This work is a hybrid of **art** and **design**:

- **Artistic Expression**: The animation evokes emotion through motion, color, and rhythm. The boat becomes a metaphor for human presence, rising and falling with nature’s pulse.
- **Design Thinking**: The structure is data-driven, with clear logic and reproducibility. Every visual element is mapped to real-world measurements.

---

## 🌍 Natural Phenomenon

The chosen phenomenon is the **tide**, caused by gravitational forces from the moon and sun. Tides are cyclical, rhythmic, and deeply connected to time—making them ideal for temporal visualization.

The dataset used contains hourly tidal height measurements for Hong Kong throughout Jan.2025.

---

## 📊 Data Visualization Strategy

The animation translates tidal data into layered visual components:

- **Wave Crest Height**: Controlled by the tide height at each timestamp  
- **Wave Shape**: A sine wave rendered as a thick, filled area to simulate water volume  
- **Boat Position**: Floats at the crest of the wave at the center of the screen  
- **Ocean Color**: Changes gradually based on time of day, simulating natural light conditions  
- **Timestamp & Tide Value**: Displayed in each frame for scientific reference

### 🌈 Time-Based Ocean Color Logic

| Time Range | Color Transition        |
|------------|-------------------------|
| 00–06      | Deep blue → Indigo      |
| 06–09      | Indigo → Light blue     |
| 09–17      | Light blue → Cyan       |
| 17–20      | Cyan → Royal blue       |
| 20–24      | Royal blue → Deep blue  |

The color transitions are smooth and continuous, avoiding abrupt shifts and enhancing realism.

---

## ⚙️ Technical Implementation

- **Language**: Python  
- **Libraries**: `matplotlib`, `pandas`, `numpy`  
- **Animation Engine**: `matplotlib.animation.FuncAnimation`  
- **Data Format**: CSV (`datetime`, `height`)  
- **Wave Rendering**: `fill_between()` with layered gradients  
- **Boat Rendering**: Custom polygon shapes (hull + sail)  
- **Color Interpolation**: RGB blending based on hour of day

---

## 📦 Output Specifications

- **Type**: Animated visualization  
- **Dimensions**: 10 x 5 inches  
- **Platform**: Python 3.x (cross-platform)  
- **Playback**: Real-time animation in desktop window  
- **Resolution**: Vector-based rendering, scalable  
- **Dependencies**: Listed in `requirements.txt`

---

## ✨ Creative Summary

This project transforms numerical tide data into a living ocean. It is both a scientific visualization and an emotional narrative. The boat, gently rising and falling with the tide, becomes a symbol of our relationship with nature—fluid, cyclical, and deeply temporal.

---

## 🧠 Author

Created by **TANG Jian**
