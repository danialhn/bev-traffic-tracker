# 🚗 Bird's-Eye View (BEV) Traffic Monitor & Speed Estimator




An Intelligent Transportation Systems (ITS) Computer Vision pipeline that transforms standard CCTV perspective footage into a calibrated **Top-Down (Bird's-Eye View)** coordinate space to track multi-class vehicles and estimate real-world instantaneous speeds ($km/h$) using **YOLOv8**, **ByteTrack**, and **Homography Geometric Transformations**.

---

## 📌 Key Features
- **Object Detection & Multi-Object Tracking:** Utilizes YOLOv8 for robust vehicle detection paired with ByteTrack for consistent ID association.
- **Homography Perspective Transformation:** Mathematically maps 2D camera pixel coordinates $(u, v)$ to real-world metric coordinates $(X, Y)$ on the road plane.
- **Real-Time Speed Estimation:** Computes vehicle displacement vectors across consecutive frame intervals to derive instantaneous metric velocity ($km/h$).
- **Dual-View Split Screen:** Real-time synchronized dashboard showing the annotated roadway alongside a top-down spatial mini-map.

---

## 📐 Mathematical Formulation

### 1. Homography Mapping
Given 4 calibrated ground control points on the roadway, the transformation matrix $H$ maps image plane coordinates to the metric ground plane:

$$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = \mathbf{H} \begin{bmatrix} u \\ v \\ 1 \end{bmatrix}$$

### 2. Metric Speed Calculation
Speed is derived from metric displacement $\Delta d$ across a sliding window of time $\Delta t$:

$$v = \frac{\|\mathbf{p}_t - \mathbf{p}_{t-\Delta t}\|_2}{\Delta t} \times 3.6 \quad [\text{km/h}]$$

---

## 🚀 Getting Started

### 1. Clone & Setup
```bash
git clone [https://github.com/](https://github.com/)<YOUR_USERNAME>/bev-traffic-tracker.git
cd bev-traffic-tracker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
