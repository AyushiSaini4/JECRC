import pdfplumber
import re
import json
from PIL import Image, ImageDraw
import os



# Regex for email and URL
email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
url_pattern = re.compile(r'(https?://[^\s]+|www\.[^\s]+)')

# Store all extracted data
extracted_data = []

def scale_bbox(bbox, scale_x, scale_y):
    x0, y0, x1, y1 = bbox
    return (x0 * scale_x, y0 * scale_y, x1 * scale_x, y1 * scale_y)

# Open PDF
with pdfplumber.open("/Users/ayushi/Desktop/LeelanauEnterprise.pdf") as pdf:
    for i, page in enumerate(pdf.pages):
        print(f"🔍 Processing page {i + 1}...")
        
        page_data = {
            "page": i + 1,
            "emails": [],
            "urls": [],
        }

        words = page.extract_words()

        # Store found items and their bounding boxes
        for word in words:
            text = word['text']
            bbox = (float(word['x0']), float(word['top']), float(word['x1']), float(word['bottom']))
            if email_pattern.match(text):
                page_data["emails"].append({"email": text, "bbox": bbox})
            elif url_pattern.match(text):
                page_data["urls"].append({"url": text, "bbox": bbox})

        extracted_data.append(page_data)

        # Save image with boxes
        image = page.to_image(resolution=150)
        pil_img = image.original.convert("RGB")
        draw = ImageDraw.Draw(pil_img)

        # Scaling factor between PDF points and image pixels
        img_width, img_height = pil_img.size
        pdf_width, pdf_height = page.width, page.height
        scale_x = img_width / pdf_width
        scale_y = img_height / pdf_height

        # Draw boxes
        for email in page_data["emails"]:
            box = scale_bbox(email["bbox"], scale_x, scale_y)
            draw.rectangle(box, outline="red", width=3)

        for url in page_data["urls"]:
            box = scale_bbox(url["bbox"], scale_x, scale_y)
            draw.rectangle(box, outline="blue", width=3)

        # Save annotated image
        out_img_path = f"page_{i+1}_annotated.png"
        pil_img.save(out_img_path)

# Save to JSON
with open("extracted_data.json", "w") as f:
    json.dump(extracted_data, f, indent=2)

print("✅ All pages processed. Annotated images and extracted_data.json saved.")
