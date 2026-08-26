

<div align="center">

# 🚗 Bird's-Eye View (BEV) Traffic Monitor & Speed Estimator
### Real-Time ITS Computer Vision & Homography Mapping Pipeline

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)](https://github.com/ultralytics/ultralytics)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

<br/>

> **An end-to-end Intelligent Transportation Systems (ITS) pipeline that bridges deep learning object tracking with planar projective geometry, transforming 2D roadway CCTV perspective into calibrated metric bird's-eye trajectories.**

---

### 🎬 Live Demo



https://github.com/user-attachments/assets/18e45d62-e49a-415f-bddd-34f2d1112538


---

</div>

## 📌 Overview

Estimating real-world vehicular dynamics from mono-camera setups is challenging due to perspective distortion. This project introduces a modular computer vision framework that:
1. Detects and tracks multi-class traffic participants (`cars`, `trucks`, `buses`, `motorcycles`).
2. Applies a **4-point planar Homography transformation matrix ($\mathbf{H}$)** to map image pixel coordinates $(u, v)$ to metric ground plane coordinates $(X, Y)$.
3. Computes instantaneous velocities ($km/h$) using a dynamic temporal sliding window.
4. Synthesizes a real-time **Dual-View Dashboard** (Camera View + Top-Down Radar mini-map).

---

## 🏗️ System Architecture

```text
[ Raw CCTV Stream ] 
        │
        ▼
[ YOLOv8 Object Detector ] ────► [ Bounding Boxes & Classes ]
        │
        ▼
[ ByteTrack Multi-Object Tracker ] ────► [ Persistent Vehicle IDs ]
        │
        ▼
[ Ground Contact Extractor (Bottom-Center Anchor) ]
        │
        ▼
[ Planar Homography Warper (H-Matrix) ] ────► [ Metric Space (X, Y) ]
        │
        ├────────────────────────┬────────────────────────┐
        ▼                        ▼                        ▼
[ Trajectory Buffer ]    [ Speed Calculation ]    [ BEV Radar Renderer ]
                                 │
                                 ▼
                     [ Real-Time Split-Screen MP4 ]
