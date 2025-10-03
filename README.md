Image-Resizer-Tool

Installation Requirements
First, install the required dependency:

bash
pip install Pillow
Usage Examples
Command Line Usage:
Resize by width (maintains aspect ratio):

bash
python image_resizer.py /path/to/images -w 800
Resize by height (maintains aspect ratio):

bash
python image_resizer.py /path/to/images -H 600
Scale down to 50%:

bash
python image_resizer.py /path/to/images -s 0.5
Exact dimensions (may distort image):

bash
python image_resizer.py /path/to/images -d 800 600 --no-aspect
Custom output folder and quality:

bash
python image_resizer.py /path/to/images -w 1200 -o /output/folder -q 85
Programmatic Usage:
python
# Using the class directly
resizer = ImageResizer()

# Resize all images in a folder to 50% scale
resizer.batch_resize(
    input_folder="/path/to/images",
    output_folder="/path/to/resized",
    scale_factor=0.5,
    quality=90
)
Features
Batch Processing: Resizes all images in a folder automatically

Multiple Resize Options: Width, height, scale factor, or exact dimensions

Aspect Ratio Maintenance: Optional aspect ratio preservation

Format Support: JPG, JPEG, PNG, BMP, TIFF, WEBP

Quality Control: Adjustable JPEG quality

Error Handling: Continues processing even if some images fail

Detailed Logging: Shows progress and summary

Flexible Output: Custom output folder support
