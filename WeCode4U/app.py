import streamlit as st
import pdfplumber
import re
import json
from PIL import Image, ImageDraw
import io

# Regex patterns
email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
url_pattern = re.compile(r'(https?://[^\s]+|www\.[^\s]+)')

st.set_page_config(page_title="PDF Email & URL Extractor", layout="wide")
st.title("📄 PDF Email & URL Extractor with Annotations")

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])




if uploaded_file:
    pdf_bytes = uploaded_file.read()
    extracted_data = []

    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for i, page in enumerate(pdf.pages):
            page_data = {
                "page": i + 1,
                "emails": [],
                "urls": [],
            }

            words = page.extract_words()
            for word in words:
                text = word['text']
                bbox = (float(word['x0']), float(word['top']), float(word['x1']), float(word['bottom']))
                if email_pattern.match(text):
                    page_data["emails"].append({"email": text, "bbox": bbox})
                elif url_pattern.match(text):
                    page_data["urls"].append({"url": text, "bbox": bbox})

            extracted_data.append(page_data)

            # Create annotated image
            image = page.to_image(resolution=150)
            pil_img = image.original.convert("RGB")
            draw = ImageDraw.Draw(pil_img)

            # Scaling factors
            img_width, img_height = pil_img.size
            pdf_width, pdf_height = page.width, page.height
            scale_x = img_width / pdf_width
            scale_y = img_height / pdf_height

            def scale_bbox(bbox, scale_x, scale_y):
                x0, y0, x1, y1 = bbox
                return (x0 * scale_x, y0 * scale_y, x1 * scale_x, y1 * scale_y)

            # Draw rectangles
            for email in page_data["emails"]:
                box = scale_bbox(email["bbox"], scale_x, scale_y)
                draw.rectangle(box, outline="red", width=3)
            for url in page_data["urls"]:
                box = scale_bbox(url["bbox"], scale_x, scale_y)
                draw.rectangle(box, outline="blue", width=3)

            st.subheader(f"📄 Page {i + 1}")
            st.image(pil_img, use_column_width=True)
            st.markdown(f"- 📧 **Emails Found**: {len(page_data['emails'])}")
            st.markdown(f"- 🔗 **URLs Found**: {len(page_data['urls'])}")

    # Download JSON
    st.download_button(
        label="📥 Download Extracted Data (JSON)",
        data=json.dumps(extracted_data, indent=2),
        file_name="extracted_data.json",
        mime="application/json"
    )
