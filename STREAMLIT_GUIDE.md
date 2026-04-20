# Streamlit Web UI Guide

## Launching the App

1. **Install dependencies** (if not already done):
   ```bash
   pip install -r requirements.txt
   ```

2. **Ensure the model is trained**:
   ```bash
   python src/train.py --data_dir dataset --epochs 25 --batch_size 16 --model_path model.pth
   ```

3. **Launch the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

4. **Open the browser** (usually opens automatically at `http://localhost:8501`)

---

## UI Features

### Sidebar Configuration
- **Detection Mode**: Select between Image or Video processing
- **Confidence Threshold**: Adjust detection sensitivity (0.1 - 0.9)
- **Height Estimation Method**:
  - 📐 **Domain Assumption**: Uses pre-defined average heights for each asset type
  - 📏 **Reference Object**: Provide pixel height and real height of a known reference for accurate scaling
- **File Uploader**: Upload your image or video file
- **Run Detection Button**: Start the detection process

### Image Mode
#### Workflow:
1. Upload an image (JPG, PNG, BMP)
2. Adjust confidence and height settings in sidebar
3. Click "Run Detection"
4. View results in two columns:
   - Left: Original uploaded image
   - Right: Annotated image with bounding boxes and height estimates
5. Download the annotated image

#### Output:
- **Detection Summary**: Total objects detected and average height
- **Detected Assets**: List of each detected object with:
  - Label (OHE Pole, Signal Pole, or Electric Box)
  - Estimated height in meters
  - Confidence score

### Video Mode
#### Workflow:
1. Upload a video file (MP4, AVI, MOV, MKV)
2. Configure settings in sidebar
3. Click "Run Detection"
4. Wait for processing (progress bar shows frame-by-frame progress)
5. Download the annotated video when complete

#### Output:
- Annotated video with bounding boxes and height labels
- Can be downloaded for offline viewing

---

## Example Workflows

### Scenario 1: Test on Synthetic Data
```powershell
# 1. Generate dataset (if not done)
python src/data_utils.py --generate --output_dir dataset --num_images 200

# 2. Train model (if not done)
python src/train.py --data_dir dataset --epochs 25 --model_path model.pth

# 3. Launch UI
streamlit run app.py

# 4. Upload: dataset/images/rail_0000.jpg
# 5. Run detection with default settings
```

### Scenario 2: Test with Reference Height
```
1. Upload an image with a known object (e.g., a person for scale)
2. In sidebar, select "📏 Reference Object"
3. Set Reference Pixel Height: (measure in image)
4. Set Reference Real Height: (actual height in meters)
5. Run Detection
6. The system will estimate heights based on the reference
```

---

## Troubleshooting

### "Model file not found: model.pth"
**Solution**: Train the model first:
```bash
python src/train.py --data_dir dataset --epochs 25 --model_path model.pth
```

### App runs but is slow
**Reason**: First inference is slow due to model loading. Subsequent detections are faster.
**Solution**: Use confidence threshold >= 0.5 for faster processing with fewer false positives.

### No detections found
**Solution**: 
- Lower the confidence threshold (try 0.3 or 0.4)
- Ensure the image contains one of the target objects: OHE Pole, Signal Pole, or Electric Box
- Test with synthetic dataset images first

### Video processing takes too long
**Note**: Video processing handles frame-by-frame, which is time-consuming.
**Solution**: Use shorter videos or limit to key frames for testing.

---

## Tips for Best Results

1. **For height estimation**: Provide a reference object if possible for more accurate scaling
2. **For detection**: Start with confidence 0.5 and lower if needed
3. **For better accuracy**: Train the model with more epochs (25-50)
4. **Test data**: Use synthetic dataset images first to verify setup

---

## Advanced: Customizing Detection

You can modify `src/inference.py` to change:
- Default height assumptions for each asset type
- NMS (Non-Maximum Suppression) IoU threshold
- Confidence thresholds

Then restart the Streamlit app to apply changes.
