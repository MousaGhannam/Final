#!/usr/bin/env python3
"""
Extract PowerPoint content including text, notes, and convert slides to images for OCR.
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check and install required dependencies."""
    try:
        from pptx import Presentation
    except ImportError:
        print("Installing python-pptx...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx", "-q"])
        from pptx import Presentation

    return Presentation

def extract_text_content(pptx_path, output_path):
    """Extract text and notes from PowerPoint."""
    from pptx import Presentation

    prs = Presentation(pptx_path)

    with open(output_path, 'w', encoding='utf-8') as f:
        for i, slide in enumerate(prs.slides, 1):
            f.write(f"\n{'='*60}\n")
            f.write(f"SLIDE {i}\n")
            f.write(f"{'='*60}\n")

            # Extract slide content
            f.write("\n--- Slide Content ---\n")
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    f.write(shape.text + "\n")

            # Extract speaker notes
            if slide.has_notes_slide:
                notes_text = slide.notes_slide.notes_text_frame.text
                if notes_text.strip():
                    f.write("\n--- Speaker Notes ---\n")
                    f.write(notes_text + "\n")

    print(f"Text content extracted to: {output_path}")

def convert_to_pdf_and_images(pptx_path, output_dir):
    """Convert PowerPoint to PDF and then to images using LibreOffice and ImageMagick/sips."""
    pptx_path = Path(pptx_path)
    output_dir = Path(output_dir)

    # Create slides directory
    slides_dir = output_dir / "slides"
    slides_dir.mkdir(exist_ok=True)

    # Convert to PDF using LibreOffice
    pdf_path = output_dir / f"{pptx_path.stem}.pdf"

    print("Converting PowerPoint to PDF...")
    try:
        result = subprocess.run([
            "soffice", "--headless", "--convert-to", "pdf",
            "--outdir", str(output_dir),
            str(pptx_path)
        ], capture_output=True, text=True, timeout=120)

        if result.returncode != 0:
            # Try alternative LibreOffice path on macOS
            result = subprocess.run([
                "/Applications/LibreOffice.app/Contents/MacOS/soffice",
                "--headless", "--convert-to", "pdf",
                "--outdir", str(output_dir),
                str(pptx_path)
            ], capture_output=True, text=True, timeout=120)
    except FileNotFoundError:
        print("LibreOffice not found. Trying alternative methods...")
        print("Please install LibreOffice or convert manually to PDF.")
        print("  brew install --cask libreoffice")
        return None
    except subprocess.TimeoutExpired:
        print("Conversion timed out.")
        return None

    if not pdf_path.exists():
        print(f"PDF conversion failed. Check if LibreOffice is installed.")
        return None

    print(f"PDF created: {pdf_path}")

    # Convert PDF pages to images using sips (built into macOS) or ImageMagick
    print("Converting PDF pages to images...")
    try:
        # Try using ImageMagick's convert (works better for multi-page PDFs)
        result = subprocess.run([
            "convert", "-density", "150", str(pdf_path),
            "-quality", "90",
            str(slides_dir / "slide-%03d.png")
        ], capture_output=True, text=True, timeout=300)

        if result.returncode == 0:
            print(f"Slide images saved to: {slides_dir}")
        else:
            print("ImageMagick conversion issue. Trying alternative...")
            # Fallback: keep PDF for reading
            print(f"PDF is available for reading: {pdf_path}")

    except FileNotFoundError:
        print("ImageMagick not found. The PDF is still available for reading.")
        print("To install ImageMagick: brew install imagemagick")
    except subprocess.TimeoutExpired:
        print("Image conversion timed out. PDF is still available.")

    return pdf_path

def main():
    pptx_file = "/Users/mousaghannam/Dropbox/Documents/UTH Informatics Certificate/BMI5315 - Quality & Outcome Improvement in Healthcare/Final/Ghannam_Mousa_Midterm.pptx"
    output_dir = Path(pptx_file).parent

    # Extract text content
    text_output = output_dir / "presentation_content.txt"
    extract_text_content(pptx_file, text_output)

    # Convert to PDF and images
    pdf_path = convert_to_pdf_and_images(pptx_file, output_dir)

    print("\n" + "="*60)
    print("EXTRACTION COMPLETE")
    print("="*60)
    print(f"\nText + Notes: {text_output}")
    if pdf_path:
        print(f"PDF (for visual reading): {pdf_path}")
        slides_dir = output_dir / "slides"
        if slides_dir.exists() and any(slides_dir.iterdir()):
            print(f"Slide images: {slides_dir}/")

if __name__ == "__main__":
    main()
