# Railway Asset Detection & Height Estimation

This project implements a from-scratch object detection pipeline for railway assets using synthetic data and a custom CNN detector. It includes preprocessing, training, inference, height estimation, and a modern Streamlit UI.

## Project Structure
- `src/`: source code modules
  - `model.py`: Custom CNN detector architecture
  - `train.py`: Training script
  - `inference.py`: Inference script
  - `data_utils.py`: Dataset generation and preprocessing
  - `loss_utils.py`: Loss functions
  - `app_utils.py`: Detector wrapper for UI
- `dataset/`: synthetic dataset generator and annotations
- `app.py`: Streamlit web UI
- `requirements.txt`: Python dependencies

## Setup
1. Create and activate a Python environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   (For PyTorch with CPU-only support on Windows, use: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`)

## Dataset
Generate a synthetic dataset by running:
```bash
python src/data_utils.py --generate --output_dir dataset --num_images 200
```

This creates images and JSON annotations for:
- `OHE Pole`
- `Signal Pole`
- `Electric Box`

## Training
Train from scratch using randomly initialized weights:
```bash
python src/train.py --data_dir dataset --epochs 25 --batch_size 16 --model_path model.pth
```

Be careful not to paste partial commands; the correct option is `--model_path`, not `--model_ppython`.

## Inference
Run detection and height estimation on an image:
```bash
python src/inference.py --image path/to/image.jpg --weights model.pth --output_path output.jpg
```

If you want to use a known reference height for better estimation:
```bash
python src/inference.py --image path/to/image.jpg --weights model.pth --output_path output.jpg --reference_pixel_height 120 --reference_real_height 1.7
```

## Height Estimation
The inference script supports pixel-to-real-world scaling using a reference object. If reference pixel height is not provided, it falls back to a domain-based height assumption.

## Streamlit Web UI
Launch the modern, interactive web interface:
```bash
streamlit run app.py
```

This opens a browser with features:
- Image & video upload
- Real-time detection with confidence adjustment
- Height estimation using reference or domain assumptions
- Visual bounding boxes with labels and heights
- Summary statistics (object count, average height)
- Download annotated results

## Notes
- No pre-trained weights are used.
- The model architecture is a custom CNN-based grid detector.
- The synthetic dataset can be replaced with real railway images and annotations.
