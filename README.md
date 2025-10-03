Image Resizer Tool

 A powerful Python-based batch image resizing tool that automatically processes all images in a folder with multiple resize options and format support.
 
Features 
>Batch Processing: Resize all images in a folder automatically

>Multiple Resize Options: Width, height, scale factor, or exact dimensions

>Aspect Ratio Maintenance: Optional aspect ratio preservation

>Format Support: JPG, JPEG, PNG, BMP, TIFF, WEBP

>Quality Control: Adjustable JPEG quality (1-100)

>Error Handling: Continues processing even if some images fail

>Detailed Logging: Shows progress and summary statistics

>Flexible Output: Custom output folder support

Installation

Prerequisites
Python 3.6 or higher

pip (Python package manager)

Step 1: Install Python
Windows:

Download Python from python.org

Run the installer

Check "Add Python to PATH" during installation

Verify installation by opening Command Prompt and typing:

cmd
python --version
macOS:

bash
# Using Homebrew
brew install python

# Or download from python.org
Linux (Ubuntu/Debian):

bash
sudo apt update
sudo apt install python3 python3-pip
Step 2: Install Required Package
Install the Pillow library for image processing:

bash
pip install Pillow
Note: If you have multiple Python versions, use:

bash
pip3 install Pillow
Step 3: Download the Script
Create a project folder:

bash
mkdir image-resizer
cd image-resizer
Save the script as image_resizer.py in this folder

Usage
Basic Command Line Usage
Resize by width (maintains aspect ratio):

bash
python image_resizer.py /path/to/your/images -w 800
Resize by height (maintains aspect ratio):

bash
python image_resizer.py /path/to/your/images -H 600
Scale down to 50%:

bash
python image_resizer.py /path/to/your/images -s 0.5
Exact dimensions (may distort image):

bash
python image_resizer.py /path/to/your/images -d 800 600 --no-aspect
Custom output folder and quality:

bash
python image_resizer.py /path/to/your/images -w 1200 -o /output/folder -q 85
Practical Examples
Resize all product images for web:

bash
python image_resizer.py ./product-photos -w 1200 -o ./web-ready -q 90
Create thumbnails:

bash
python image_resizer.py ./original-images -w 300 -o ./thumbnails
Reduce image size by 50%:

bash
python image_resizer.py ./large-images -s 0.5 -o ./optimized
Programmatic Usage
You can also use the resizer in your own Python scripts:

python
from image_resizer import ImageResizer

resizer = ImageResizer()

# Resize all images to 50% scale
resizer.batch_resize(
    input_folder="/path/to/images",
    output_folder="/path/to/resized",
    scale_factor=0.5,
    quality=90
)

# Resize to specific width
resizer.batch_resize(
    input_folder="/path/to/images",
    output_folder="/path/to/resized",
    width=800,
    quality=85
)
Command Line Options
Option	Description	Example
input_folder	Path to folder containing images (required)	./photos
-w, --width	Target width (maintains aspect ratio)	-w 800
-H, --height	Target height (maintains aspect ratio)	-H 600
-s, --scale	Scale factor	-s 0.5
-d, --dimensions	Exact width and height	-d 800 600
-o, --output	Custom output folder	-o ./resized
--no-aspect	Disable aspect ratio (with -d)	--no-aspect
-q, --quality	JPEG quality (1-100)	-q 90
--help	Show help message	--help
Supported Image Formats
JPEG/JPG

PNG

BMP

TIFF

WEBP

Output Structure
The tool creates resized images in the output folder with _resized appended to filenames:

text
original-folder/
├── image1.jpg
├── image2.png
└── image3.bmp

resized/ (or your custom output folder)
├── image1_resized.jpg
├── image2_resized.png
└── image3_resized.bmp
Troubleshooting
Common Issues
"ModuleNotFoundError: No module named 'PIL'"

bash
pip install Pillow
"Folder does not exist"

Check the folder path spelling

Use absolute paths if needed

"No supported images found"

Ensure images are in supported formats

Check if images exist in the specified folder

Permission errors

Run as administrator (Windows) or use sudo (Linux/macOS)

Check folder permissions

Getting Help
Run the script without arguments to see usage examples:

bash
python image_resizer.py
View all available options:

bash
python image_resizer.py --help
Project Structure
text
image-resizer/
├── image_resizer.py    # Main script
├── README.md           # This file
├── images/             # Your input images folder
└── resized/           # Output folder (auto-created)
License
This tool is free to use for personal and commercial projects.

Contributing
Feel free to modify and extend the script according to your needs. Common enhancements include:

Adding more image format support

Implementing additional resize algorithms

Adding watermark functionality

Creating a GUI version

Happy Image Processing! 🖼️
