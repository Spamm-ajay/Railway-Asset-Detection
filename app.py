import streamlit as st
import cv2
import numpy as np
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).parent / "src"))

from app_utils import RailwayDetector

st.set_page_config(
    page_title="Railway Asset Detection",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        .main { padding: 2rem 1rem; }
        .stTitle { font-size: 2.5rem; margin-bottom: 1rem; }
        .metric-card { 
            background-color: #f0f2f6; 
            padding: 1rem; 
            border-radius: 0.5rem;
            text-align: center;
        }
        .detection-item {
            background-color: #e8f4f8;
            padding: 1rem;
            border-left: 4px solid #0066cc;
            margin: 0.5rem 0;
            border-radius: 0.25rem;
        }
    </style>
""", unsafe_allow_html=True)

st.title("🚆 Railway Asset Detection & Height Estimation")

MODEL_PATH = "model.pth"
if not Path(MODEL_PATH).exists():
    st.error(f"❌ Model file not found: {MODEL_PATH}. Please train the model first using `python src/train.py`")
    st.stop()

@st.cache_resource
def load_detector():
    return RailwayDetector(MODEL_PATH)

detector = load_detector()

with st.sidebar:
    st.header("⚙️ Configuration")
    
    mode = st.radio("Detection Mode", options=["🖼️ Image", "🎥 Video"], horizontal=False)
    confidence = st.slider("Confidence Threshold", min_value=0.1, max_value=0.9, value=0.5, step=0.05)
    reference_mode = st.radio("Height Estimation", options=["📐 Domain Assumption", "📏 Reference Object"], horizontal=False)
    
    reference_pixel_height = None
    reference_real_height = None
    if reference_mode == "📏 Reference Object":
        col1, col2 = st.columns(2)
        with col1:
            reference_pixel_height = st.number_input("Reference Pixel Height", min_value=1, value=100)
        with col2:
            reference_real_height = st.number_input("Reference Real Height (m)", min_value=0.1, value=1.7)

uploaded_file = None
if mode == "🖼️ Image":
    uploaded_file = st.file_uploader("Upload Railway Image", type=["jpg", "jpeg", "png", "bmp"])
else:
    uploaded_file = st.file_uploader("Upload Railway Video", type=["mp4", "avi", "mov", "mkv"])

run_detection = st.button("🚀 Run Detection", use_container_width=True)

if uploaded_file is None:
    st.info("👈 Upload an image or video to get started!")
    st.stop()

if mode == "🖼️ Image":
    st.header("📊 Detection Results")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Uploaded Image")
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        st.image(image, channels="BGR", use_column_width=True)
    
    if run_detection:
        with st.spinner("🔍 Running detection..."):
            try:
                output_image, detections = detector.process_image(
                    image,
                    conf_threshold=confidence,
                    reference_pixel_height=reference_pixel_height,
                    reference_real_height=reference_real_height
                )
                
                with col2:
                    st.subheader("Detection Output")
                    st.image(output_image, channels="BGR", use_column_width=True)
                    
                    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
                        cv2.imwrite(tmp.name, output_image)
                        with open(tmp.name, "rb") as f:
                            st.download_button(
                                label="⬇️ Download Result",
                                data=f.read(),
                                file_name="detection_result.jpg",
                                mime="image/jpeg"
                            )
                
                st.subheader("📈 Detection Summary")
                
                if detections:
                    col_count, col_avg = st.columns(2)
                    with col_count:
                        st.metric("Objects Detected", len(detections))
                    with col_avg:
                        avg_height = np.mean([d["height"] for d in detections])
                        st.metric("Average Height", f"{avg_height:.2f} m")
                    
                    st.subheader("🏷️ Detected Assets")
                    for idx, det in enumerate(detections, 1):
                        st.markdown(
                            f"<div class='detection-item'>"
                            f"<strong>{idx}. {det['label']}</strong><br>"
                            f"Height: {det['height']:.2f} m | Confidence: {det['confidence']:.2%}"
                            f"</div>",
                            unsafe_allow_html=True
                        )
                else:
                    st.warning("⚠️ No objects detected. Try lowering the confidence threshold.")
                    
            except Exception as e:
                st.error(f"❌ Error during detection: {str(e)}")

else:
    st.header("🎬 Video Detection")
    
    if run_detection:
        with st.spinner("🎥 Processing video... This may take a while."):
            try:
                with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp_input:
                    tmp_input.write(uploaded_file.read())
                    tmp_input.flush()
                    
                    output_path = tmp_input.name.replace(".mp4", "_output.mp4")
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    def progress_callback(current, total):
                        progress_bar.progress(current / total)
                        status_text.text(f"Processing frame {current}/{total}")
                    
                    output_path = detector.process_video(
                        tmp_input.name,
                        output_path,
                        conf_threshold=confidence,
                        reference_pixel_height=reference_pixel_height,
                        reference_real_height=reference_real_height,
                        progress_callback=progress_callback
                    )
                    
                    status_text.text("✅ Video processing complete!")
                    
                    with open(output_path, "rb") as f:
                        st.download_button(
                            label="⬇️ Download Annotated Video",
                            data=f.read(),
                            file_name="detection_result.mp4",
                            mime="video/mp4"
                        )
                    
                    st.video(output_path)
                    
            except Exception as e:
                st.error(f"❌ Error during video processing: {str(e)}")

st.divider()
st.markdown("""
<div style='text-align: center; color: #888; font-size: 0.9rem; padding: 1rem;'>
    <strong>ℹ️ Information</strong><br>
    This system detects railway infrastructure assets (OHE Poles, Signal Poles, Electric Boxes)<br>
    and estimates their real-world height using computer vision.
</div>
""", unsafe_allow_html=True)
