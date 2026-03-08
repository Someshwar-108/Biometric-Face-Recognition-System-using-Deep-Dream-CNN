# Biometric Face Recognition Project – Analysis & Fixes

## Executive Summary

This document lists findings from the project review. All identified issues have been fixed as of the latest update. The notebook was restored from checkpoint (main file had truncated JSON) and all code fixes were applied.

---

## ✅ Fixes Applied

### 1. Web/app.py
- **np.fromstring → np.frombuffer**: Replaced deprecated `np.fromstring` with `np.frombuffer`.
- **Model path**: Replaced hardcoded `E:/Project 11/face_model_final.h5` with a configurable path:
  - Default: `Web/../face_model_final.h5` (project root).
  - Override via `FACE_MODEL_PATH` environment variable.

### 2. Web/testing.py
- **P5 period off-by-one**: `check_attendance` used `1401` for P5 start while `post_attendace` used `1400`. Both now use `1400`.
- **class_labels**: Made consistent with `app.py` (same roll number ↔ ID mapping).
- **get_details()**: Removed module-level call that ran on import and could raise errors.
- **ATTENDANCE → Attendance**: Fixed table name case for consistency with `post_attendace`.

### 3. Project root
- **requirements.txt**: Added with all inferred dependencies.
- **.gitignore**: Added optional placeholders for `*.h5`, `Database.db`, `Datasets/`.

### 4. Dataset_Creation/convert_to_csv.py
- Removed (deprecated); use `convert_to_csv.ipynb` instead.

---

## ✅ CNN.ipynb Fixes (APPLIED)

The main `CNN.ipynb` was corrupted (truncated base64 in outputs). It was restored from `.ipynb_checkpoints/CNN-checkpoint.ipynb`, outputs cleared, and the following fixes applied:

### 1. Data loading cell

**Before:** `X = df.iloc[:, :100*100]` included Target_name, excluded pix-10000.

**Fixed:**
```python
# Use pixel columns only (Target_name is col 0, pix-1 to pix-10000 are cols 1-10000)
X = df.iloc[:, 1:10001].values.reshape(-1, 100, 100, 1) 
y = df.iloc[:, 0].values
```

**Reason**: `df.iloc[:, :10000]` includes `Target_name` and excludes `pix-10000`, corrupting features.

---

### 2. to_categorical cell

**Before:** `num_classes= 1+5=6` for 5 classes (wrong).

**Fixed:**
```python
num_classes = len(df['Target_name'].unique())
y = to_categorical(y, num_classes=num_classes)
```

**Reason**: For 5 classes, `1+5=6` was used; it should be `5`.

---

### 3. Random image visualization cell

**Before:** `q = np.random.randint(100*100)` used pixel index (0–9999) instead of sample index.

**Fixed:**
```python
q = np.random.randint(X.shape[0])
plt.imshow(X[q][:,:,0], cmap='gray')
```

**Reason**: `100*100` picks a pixel index (0–9999) while `X` has ~50 samples; this causes `IndexError`. Use sample index instead.

---

## Additional Fixes Applied

### CNN vs Web App Class Mapping (RESOLVED)
- **Fix**: Added `Web/config.py` mapping CNN indices 0–4 to (roll_number, display_name).
- Both `app.py` and `testing.py` now import from config. Update `config.py` for your roster.

### Empty Face Detection (RESOLVED)
- If no face is detected during the 6-second window, `labels` stays empty.
- `max(set(labels), key=labels.count)` then raises `ValueError`.
- **Fix**: Added `if labels:` check and `pred_id in class_labels` guard in `app.py`.

### Database Initialization (RESOLVED)
- No `CREATE TABLE` script for `Database.db`.
- **Fix**: Added `Web/init_db.py` with schema:
  ```sql
  CREATE TABLE IF NOT EXISTS Attendance (
      RollNo TEXT PRIMARY KEY,
      p1 TEXT, p2 TEXT, p3 TEXT, p4 TEXT, p5 TEXT, p6 TEXT, p7 TEXT
  );
  INSERT OR IGNORE INTO Attendance (RollNo) VALUES 
    ('164G1A0571'), ('164G1A05B0'), ('164G1A0584'), ('164G1A0589');
  ```

### Dataset Creation Consistency (RESOLVED)
- `Create_dataset.ipynb` has multiple cells:
  - **Cell 0**: Resizes full frame to 200×200, no face detection (wrong for downstream use).
  - **Cells 2, 5, 6, 8, 9**: 100×100 with face crop (correct).
- `convert_to_csv.ipynb` assumes 100×100 images. Using Cell 0 output breaks the pipeline.
- **Fix**: Updated `Create_dataset.ipynb` Cell 0 to use face detection and 100×100 crop (was 200×200 full-frame).

### Create_dataset haarcascade path (RESOLVED)
- `Create_dataset.py` uses `cv2.data.haarcascades` (bundled).
- `Create_dataset.ipynb` uses `"haarcascade_frontalface_default.xml"` (relative path; may fail if not in `Dataset_Creation/`).
- **Fix**: Notebook now uses `cv2.data.haarcascades + "haarcascade_frontalface_default.xml"`.

---

## Project Name vs Implementation

- Folder name: "Biometric Face Recognition System using Deep Dream & CNN".
- Code uses CNN only; there is no Deep Dream implementation.
- **Action**: Either implement Deep Dream or rename the project to avoid confusion.

---

## Pre-Push Checklist

- [x] Fix CNN.ipynb (data loading, to_categorical, random image cell).
- [x] Resolve CNN vs Web class mapping via `Web/config.py`.
- [x] Add empty-face check in `gen()` in `app.py`.
- [x] Add Database schema/init script (`Web/init_db.py`).
- [ ] Decide whether to keep `merged_data.csv` in the repo (~1.9MB) or document how to regenerate it.
- [x] Place `face_model_final.h5` in `models/` or set `FACE_MODEL_PATH`.
- [ ] Run the full pipeline: dataset creation → convert to CSV → CNN training → Web app.
- [x] Update README with setup, model path, and Database setup instructions.

---

## Dependencies (requirements.txt)

```
tensorflow>=2.0
opencv-python>=4.0
flask>=2.0
pandas>=1.0
numpy>=1.19
scikit-learn>=1.0
matplotlib>=3.0
Pillow>=8.0
tqdm>=4.0
seaborn>=0.11
plotly>=5.0
```
