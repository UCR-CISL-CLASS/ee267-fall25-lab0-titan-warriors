# EE267 - Lab 0: Titan Warriors

**Author:** Bhargav Srikanta prasad and Thi Thi Khine  

---

## 📘 Overview
This repository contains the implementation for **EE267 Lab 0**

It includes the following components:

- **Traffic Generation**  
- **Automatic and Manual Vehicle Control**
- **Synchronous Simulation Mode**
- **Object Detection & Bounding Boxes**
- **Semantic Segmentation Visualization**
- **Lab Report (PDF)**

---

## 📁 Repository Structure

```
.
├── agents/                         # CARLA agent utilities (autopilot, sensors)
├── output/                         # Generated results, bounding boxes, and visualizations
│   └── instance_segmentation.png
│
├── BoundingBoxes.py                # Object detection and bounding box visualization
├── Segmentation.py                 # Semantic segmentation logic
├── TrafficGenerator.py             # Random traffic generation
├── automatic_control.py            # Script for autopilot behavior
├── manual_control.py               # Script for manual driving via keyboard
├── synchronous_mode.py             # Enables synchronous stepping in CARLA
│
├── EE267 Lab0 report_10112025.pdf  # Lab report
├── LICENSE                         
├── README.md                       # Project documentation
└── .gitignore                      
```

---



## ⚙️ Requirements

### Software
- **CARLA 0.9.15**
- **Python ≥ 3.8**
- **CUDA Toolkit (Optional, for GPU rendering)**
- **Pygame**, **OpenCV**, **NumPy**, **Matplotlib**

### Installation

```bash
# Clone repository
git clone https://github.com/UCR-CISL-CLASS/ee267-fall25-lab0-titan-warriors.git
cd ee267-fall25-lab0-titan-warriors

# Install dependencies
pip install numpy opencv-python pygame matplotlib
```

Ensure CARLA is running:
```bash
./CarlaUE4.sh -quality-level=Epic
```

---

## ▶️ Usage

### 1. **Manual Control**
```bash
python3 manual_control.py
```
Use arrow keys or WASD to control the vehicle.

### 2. **Automatic Control**
```bash
python3 automatic_control.py
```
Vehicle drives autonomously using CARLA’s autopilot.

### 3. **Generate Traffic**
```bash
python3 TrafficGenerator.py
```

### 4. **Run Bounding Box Visualization**
```bash
python3 BoundingBoxes.py
```

### 5. **Run Semantic Segmentation**
```bash
python3 Segmentation.py
```

---

## 🧾 Report
Observations and screenshorts are in:  
📄 **EE267 Lab 0 Report (10112025)**

---

## 📜 License
This project is licensed under the **MIT License**.  
See the [LICENSE](./LICENSE) file for more information.

