# 🧠 Fall Detection IMU & Video Dataset

A multi-modal dataset for **fall detection and pre-fall prediction** research, containing synchronized **6-axis IMU sensor data** (accelerometer + gyroscope) and **video recordings** of human activities.

---

## 📋 Dataset Overview

| Property | Details |
|----------|---------|
| **Activities** | 5 (Walk, Sit, Disturbance Walk, Backward Fall, Forward Fall) |
| **Participants** | 4 |
| **Takes per participant** | 5 |
| **Total sessions** | 95 |
| **Sensor channels** | 6-axis IMU (3-axis accelerometer + 3-axis gyroscope) |
| **Modalities** | Sensor data (CSV) + Video (MP4) |

---

## 📂 Folder Structure

```
DATASET/
├── Daily_Activity_01/       # Walking (normal)
├── Daily_Activity_02/       # Sitting
├── Daily_Activity_03/       # Disturbance Walk
├── Daily_Activity_04/       # Backward Fall
├── Daily_Activity_05/       # Forward Fall
└── README.md
```

---

## 🏷️ File Naming Convention

Each file follows the pattern:

```
{activity}_{person}_{take}_{type}.{ext}
```

| Segment | Description | Values |
|---------|-------------|--------|
| `activity` | Activity being performed | `walk`, `sit`, `dist_walk`, `fall_bwd`, `fall_fwd` |
| `person` | Participant ID | `P01`, `P02`, `P03`, `P04` |
| `take` | Trial/repetition number | `T01` – `T05` |
| `type` | Content type | `data` (sensor CSV), `video` (MP4 recording) |

**Examples:**
- `walk_P01_T01_data.csv` → Walking, Person 1, Take 1, Sensor Data
- `fall_fwd_P03_T02_video.mp4` → Forward Fall, Person 3, Take 2, Video

---

## 🏃 Activities

| # | Folder | Prefix | Activity | Category |
|---|--------|--------|----------|----------|
| 1 | `Daily_Activity_01` | `walk` | Normal Walking | ADL |
| 2 | `Daily_Activity_02` | `sit` | Sitting Down | ADL |
| 3 | `Daily_Activity_03` | `dist_walk` | Disturbance/Abnormal Walk | ADL / Pre-fall |
| 4 | `Daily_Activity_04` | `fall_bwd` | Backward Fall | Fall |
| 5 | `Daily_Activity_05` | `fall_fwd` | Forward Fall | Fall |

> **ADL** = Activities of Daily Living

---

## 📊 Sensor Data Format (CSV)

Each CSV file contains the following columns:

| Column | Type | Description |
|--------|------|-------------|
| `timestamp` | float | Elapsed time in seconds since recording start |
| `ax_raw` | int | Accelerometer X-axis (raw) |
| `ay_raw` | int | Accelerometer Y-axis (raw) |
| `az_raw` | int | Accelerometer Z-axis (raw) |
| `gx_raw` | int | Gyroscope X-axis (raw) |
| `gy_raw` | int | Gyroscope Y-axis (raw) |
| `gz_raw` | int | Gyroscope Z-axis (raw) |
| `state` | int | Activity state flag (`0` = normal, `1` = anomalous/fall event, `2` = pre-fall) |

### Sample

```csv
timestamp,ax_raw,ay_raw,az_raw,gx_raw,gy_raw,gz_raw,state
0.04509,-1988,-9088,1176,-5000,7844,-14478,0
0.04510,-3620,-17804,-2188,-3733,1368,-10269,0
0.04511,-6276,-13036,1076,-3854,-5249,-5366,0
```

---

## 🎥 Video Files (MP4)

- **Format:** MP4 (`mp4v` codec)
- **Frame Rate:** 20 FPS
- **Purpose:** Visual ground truth for activity verification and annotation

---

## 🔧 Data Collection Setup

Data was collected using:
- **Sensor:** ESP32 microcontroller with a 6-axis IMU (MPU6050/similar)
- **Communication:** TCP socket connection (port 5000)
- **Video:** Webcam via OpenCV
- **Synchronization:** Timestamps relative to recording start time

---

## 📈 Data Availability

| Activity | P01 | P02 | P03 | P04 |
|----------|:---:|:---:|:---:|:---:|
| Walk | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes |
| Sit | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes |
| Dist Walk | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes |
| Fall Bwd | ✅ 5 takes | ❌ N/A | ✅ 5 takes | ✅ 5 takes |
| Fall Fwd | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes | ✅ 5 takes |

> ⚠️ **Note:** Person 2 (P02) does not have Backward Fall recordings.

---

## 📁 File Statistics

| Metric | Count |
|--------|:-----:|
| Total CSV files | 95 |
| Total MP4 files | 95 |
| Total files | 190 |
| Rows per CSV | ~300 – 4,000+ |
| CSV file sizes | ~17 KB – 224 KB |
| MP4 file sizes | ~68 KB – 1.1 MB |

---

## 🚀 Usage

This dataset is suitable for:
- **Fall detection** using IMU sensor data
- **Pre-fall prediction** (identifying fall precursors)
- **Activity recognition** (classifying ADL vs fall activities)
- **Multi-modal learning** (combining sensor + video data)
- **Time-series classification** with deep learning (LSTM, CNN, Transformers)

---

## 📜 License

This dataset is intended for academic and research purposes.

---

## 📬 Citation

If you use this dataset in your research, please cite it appropriately.
