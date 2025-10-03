import os
from PIL import Image
import argparse
from pathlib import Path

class ImageResizer:
    def __init__(self):
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    
    def get_images_in_folder(self, folder_path):
        """Get all image files from the specified folder"""
        folder = Path(folder_path)
        if not folder.exists():
            raise ValueError(f"Folder '{folder_path}' does not exist")
        
        images = []
        for ext in self.supported_formats:
            images.extend(folder.glob(f'*{ext}'))
            images.extend(folder.glob(f'*{ext.upper()}'))
        
        return sorted(images)
    
    def resize_image(self, image_path, output_path, width=None, height=None, 
                    scale_factor=None, maintain_aspect=True, quality=95):
        """Resize a single image with various options"""
        try:
            with Image.open(image_path) as img:
                original_width, original_height = img.size
                
                # Calculate new dimensions
                if scale_factor:
                    new_width = int(original_width * scale_factor)
                    new_height = int(original_height * scale_factor)
                elif width and height:
                    if maintain_aspect:
                        # Calculate dimensions while maintaining aspect ratio
                        ratio = min(width/original_width, height/original_height)
                        new_width = int(original_width * ratio)
                        new_height = int(original_height * ratio)
                    else:
                        new_width = width
                        new_height = height
                elif width:
                    ratio = width / original_width
                    new_height = int(original_height * ratio)
                    new_width = width
                elif height:
                    ratio = height / original_height
                    new_width = int(original_width * ratio)
                    new_height = height
                else:
                    raise ValueError("Must specify either width, height, or scale factor")
                
                # Resize image
                resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
                # Save image
                output_path = Path(output_path)
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Determine format and save with appropriate parameters
                if output_path.suffix.lower() in ['.jpg', '.jpeg']:
                    resized_img.save(output_path, 'JPEG', quality=quality, optimize=True)
                elif output_path.suffix.lower() == '.png':
                    resized_img.save(output_path, 'PNG', optimize=True)
                else:
                    resized_img.save(output_path)
                
                return True, (new_width, new_height)
                
        except Exception as e:
            return False, str(e)
    
    def batch_resize(self, input_folder, output_folder=None, **kwargs):
        """Resize all images in the input folder"""
        images = self.get_images_in_folder(input_folder)
        
        if not images:
            print("No supported images found in the specified folder.")
            return
        
        # Set output folder
        if output_folder is None:
            output_folder = Path(input_folder) / "resized"
        else:
            output_folder = Path(output_folder)
        
        output_folder.mkdir(parents=True, exist_ok=True)
        
        successful = 0
        failed = []
        
        print(f"Found {len(images)} images to process...")
        print(f"Output folder: {output_folder}")
        
        for image_path in images:
            output_path = output_folder / f"{image_path.stem}_resized{image_path.suffix}"
            
            success, result = self.resize_image(image_path, output_path, **kwargs)
            
            if success:
                new_width, new_height = result
                print(f"✓ Resized {image_path.name} -> {new_width}x{new_height}")
                successful += 1
            else:
                error_msg = result
                print(f"✗ Failed to resize {image_path.name}: {error_msg}")
                failed.append((image_path.name, error_msg))
        
        # Print summary
        print(f"\n{'='*50}")
        print(f"RESIZE SUMMARY:")
        print(f"Successful: {successful}")
        print(f"Failed: {len(failed)}")
        
        if failed:
            print("\nFailed images:")
            for name, error in failed:
                print(f"  {name}: {error}")

def main():
    parser = argparse.ArgumentParser(description='Batch Image Resizer Tool')
    parser.add_argument('input_folder', help='Path to the folder containing images')
    parser.add_argument('-o', '--output', help='Output folder path (default: input_folder/resized)')
    
    # Resize options
    size_group = parser.add_mutually_exclusive_group(required=True)
    size_group.add_argument('-w', '--width', type=int, help='Target width (maintains aspect ratio)')
    size_group.add_argument('-H', '--height', type=int, help='Target height (maintains aspect ratio)')
    size_group.add_argument('-s', '--scale', type=float, help='Scale factor (e.g., 0.5 for 50%%)')
    size_group.add_argument('-d', '--dimensions', nargs=2, type=int, 
                          metavar=('WIDTH', 'HEIGHT'), 
                          help='Exact dimensions (use --no-aspect to disable aspect ratio)')
    
    parser.add_argument('--no-aspect', action='store_true', 
                       help='Do not maintain aspect ratio when using exact dimensions')
    parser.add_argument('-q', '--quality', type=int, default=95,
                       help='JPEG quality (1-100, default: 95)')
    
    args = parser.parse_args()
    
    # Create resizer instance
    resizer = ImageResizer()
    
    # Prepare resize parameters
    resize_kwargs = {
        'quality': max(1, min(100, args.quality))
    }
    
    if args.width:
        resize_kwargs['width'] = args.width
    elif args.height:
        resize_kwargs['height'] = args.height
    elif args.scale:
        resize_kwargs['scale_factor'] = args.scale
    elif args.dimensions:
        resize_kwargs['width'] = args.dimensions[0]
        resize_kwargs['height'] = args.dimensions[1]
        resize_kwargs['maintain_aspect'] = not args.no_aspect
    
    # Perform batch resize
    try:
        resizer.batch_resize(args.input_folder, args.output, **resize_kwargs)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # If no command line arguments, run with example usage
    import sys
    if len(sys.argv) == 1:
        print("Image Resizer Tool - Batch Image Processing")
        print("=" * 50)
        print("\nUsage examples:")
        print("1. Resize by width: python image_resizer.py /path/to/images -w 800")
        print("2. Resize by height: python image_resizer.py /path/to/images -H 600")
        print("3. Scale down: python image_resizer.py /path/to/images -s 0.5")
        print("4. Exact dimensions: python image_resizer.py /path/to/images -d 800 600")
        print("5. With custom output: python image_resizer.py /path/to/images -w 800 -o /output/folder")
        print("\nRun with --help for all options.")
    else:
        main()
