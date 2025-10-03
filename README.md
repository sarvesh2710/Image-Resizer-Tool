🖼️ Batch Image Resizer Tool

A powerful and efficient Python tool for batch resizing and converting images. Automate your image processing workflow with multiple resize options and format support.

✨ Features

🚀 Batch Processing - Resize all images in a folder automatically
📐 Multiple Resize Options - Width, height, scale factor, or exact dimensions
🔍 Aspect Ratio Maintenance - Optional aspect ratio preservation
🖼️ Multi-Format Support - JPG, JPEG, PNG, BMP, TIFF, WEBP
🎯 Quality Control - Adjustable JPEG quality (1-100)
⚡ Error Handling - Continues processing even if some images fail
📊 Detailed Logging - Real-time progress and summary statistics
📁 Flexible Output - Custom output folder support

📦 Installation
Prerequisites
Python 3.6 or higher
pip (Python package manager)

Step-by-Step Setup
1. Clone or Download the Repository
git clone https://github.com/yourusername/image-resizer-tool.git
cd image-resizer-tool

2. Install Required Dependencies
pip install Pillow.

3. Verify Installation
pip show Pillow

📊 Output Structure
text
original-folder/
├── photo1.jpg
├── photo2.png
└── photo3.bmp

resized/ (output folder)
├── photo1_resized.jpg
├── photo2_resized.png
└── photo3_resized.bmp
