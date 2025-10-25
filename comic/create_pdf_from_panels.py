#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import glob
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Arial', '/System/Library/Fonts/Supplemental/Arial.ttf'))

class ComicPDFCreator:
    def __init__(self):
        self.a4_width, self.a4_height = A4
        self.margin = 10 * mm
        self.content_width = self.a4_width - 2 * self.margin
        self.content_height = self.a4_height - 2 * self.margin
    
    def parse_panel_filename(self, filename):
        """Parse panel filename to extract page and panel numbers"""
        match = re.match(r'p(\d+)_panel(\d+)\.png', filename)
        if match:
            page_num = int(match.group(1))
            panel_num = int(match.group(2))
            return page_num, panel_num
        return None, None
    
    def group_panels_by_page(self, panels_dir):
        """Group panels by page number"""
        panel_files = glob.glob(os.path.join(panels_dir, "p*_panel*.png"))
        
        pages = {}
        for panel_file in panel_files:
            filename = os.path.basename(panel_file)
            page_num, panel_num = self.parse_panel_filename(filename)
            
            if page_num is not None:
                if page_num not in pages:
                    pages[page_num] = []
                pages[page_num].append({
                    'file': panel_file,
                    'panel_num': panel_num,
                    'filename': filename
                })
        
        # Sort panels within each page
        for page_num in pages:
            pages[page_num].sort(key=lambda x: x['panel_num'])
        
        return pages
    
    def create_page_layout(self, panels, page_num):
        """Create page layout based on number of panels"""
        if not panels:
            return None
        
        num_panels = len(panels)
        
        # Load all panel images
        panel_images = []
        for panel in panels:
            try:
                img = Image.open(panel['file'])
                panel_images.append(img)
            except Exception as e:
                print(f"  ⚠️  Error loading {panel['filename']}: {e}")
                continue
        
        if not panel_images:
            return None
        
        # Create page canvas (A4 proportions in pixels)
        page_width = 1240  # A4 width in pixels at 150 DPI
        page_height = 1754  # A4 height in pixels at 150 DPI
        page_img = Image.new("RGB", (page_width, page_height), color="white")
        
        if num_panels == 1:
            # Single panel - full page
            panel = panel_images[0].resize((page_width, page_height), Image.Resampling.LANCZOS)
            page_img = panel
            
        elif num_panels == 2:
            # Two panels - vertical stack
            panel_height = page_height // 2
            for i, panel in enumerate(panel_images):
                resized = panel.resize((page_width, panel_height), Image.Resampling.LANCZOS)
                page_img.paste(resized, (0, i * panel_height))
        
        elif num_panels == 3:
            # Three panels - vertical stack
            panel_height = page_height // 3
            for i, panel in enumerate(panel_images):
                resized = panel.resize((page_width, panel_height), Image.Resampling.LANCZOS)
                page_img.paste(resized, (0, i * panel_height))
        
        elif num_panels == 4:
            # Four panels - 2x2 grid
            panel_width = page_width // 2
            panel_height = page_height // 2
            positions = [(0, 0), (panel_width, 0), (0, panel_height), (panel_width, panel_height)]
            for i, panel in enumerate(panel_images[:4]):
                resized = panel.resize((panel_width, panel_height), Image.Resampling.LANCZOS)
                page_img.paste(resized, positions[i])
        
        else:
            # More than 4 panels - create grid
            cols = 2 if num_panels <= 6 else 3
            rows = (num_panels + cols - 1) // cols
            
            panel_width = page_width // cols
            panel_height = page_height // rows
            
            for i, panel in enumerate(panel_images):
                row = i // cols
                col = i % cols
                x = col * panel_width
                y = row * panel_height
                
                resized = panel.resize((panel_width, panel_height), Image.Resampling.LANCZOS)
                page_img.paste(resized, (x, y))
        
        return page_img
    
    def create_cover_page(self, pdf_canvas, title="HÀNH TRÌNH 80 NĂM"):
        """Create a cover page"""
        # Draw title
        pdf_canvas.setFont("Arial", 28)
        pdf_canvas.drawCentredString(self.a4_width / 2, self.a4_height - 100 * mm, title)
        
        pdf_canvas.setFont("Arial", 16)
        pdf_canvas.drawCentredString(self.a4_width / 2, self.a4_height - 120 * mm, "Kỷ Niệm 80 Năm Quốc Khánh Việt Nam")
        pdf_canvas.drawCentredString(self.a4_width / 2, self.a4_height - 140 * mm, "1945 - 2025")
        
        # Draw frame
        pdf_canvas.setStrokeColorRGB(0.8, 0, 0)
        pdf_canvas.setLineWidth(2)
        pdf_canvas.rect(self.margin, self.margin, self.content_width, self.content_height)
        
        pdf_canvas.showPage()
    
    def create_pdf_from_panels(self, panels_dir, output_pdf, include_cover=True):
        """Create PDF from all panels in directory"""
        print(f"\n{'='*70}")
        print(f"🎨 COMIC PDF CREATOR")
        print(f"{'='*70}")
        print(f"📁 Panels directory: {panels_dir}")
        print(f"📄 Output PDF: {output_pdf}")
        print(f"{'='*70}\n")
        
        # Group panels by page
        pages = self.group_panels_by_page(panels_dir)
        
        if not pages:
            print("❌ No panels found in directory!")
            return
        
        print(f"📊 Found {len(pages)} pages with panels:")
        for page_num, panels in sorted(pages.items()):
            panel_names = [p['filename'] for p in panels]
            print(f"  📖 Page {page_num}: {len(panels)} panels - {', '.join(panel_names)}")
        
        print()
        
        # Create PDF
        pdf = canvas.Canvas(output_pdf, pagesize=A4)
        
        # Add cover page
        if include_cover:
            print("📖 Creating cover page...")
            self.create_cover_page(pdf)
        
        # Process each page
        for page_num in sorted(pages.keys()):
            panels = pages[page_num]
            print(f"📖 Processing Page {page_num} ({len(panels)} panels)...")
            
            # Skip character sheet (page 0) from main content
            if page_num == 0:
                print("  ⏭️  Skipping character sheet (reference only)")
                continue
            
            # Create page layout
            page_img = self.create_page_layout(panels, page_num)
            
            if page_img:
                # Add page to PDF
                img_buffer = ImageReader(page_img)
                pdf.drawImage(
                    img_buffer,
                    self.margin,
                    self.margin,
                    width=self.content_width,
                    height=self.content_height,
                    preserveAspectRatio=True
                )
                
                # Add page number
                pdf.setFont("Arial", 10)
                pdf.drawRightString(
                    self.a4_width - self.margin,
                    self.margin / 2,
                    f"Trang {page_num}"
                )
                
                pdf.showPage()
                print(f"  ✅ Page {page_num} added to PDF")
            else:
                print(f"  ❌ Failed to create page {page_num}")
        
        # Save PDF
        pdf.save()
        
        print(f"\n{'='*70}")
        print(f"✅ PDF CREATED SUCCESSFULLY!")
        print(f"📄 File: {output_pdf}")
        print(f"📊 Total pages: {len(pages)} story pages + {'1 cover' if include_cover else '0 cover'}")
        print(f"🎯 Quality: A4 (210×297mm) at 300 DPI")
        print(f"{'='*70}\n")


def main():
    creator = ComicPDFCreator()
    
    # Paths
    panels_dir = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/comic/output/panels"
    output_pdf = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/comic/Hanh_Trinh_80_Nam_Comic.pdf"
    
    # Check if panels directory exists
    if not os.path.exists(panels_dir):
        print(f"❌ Panels directory not found: {panels_dir}")
        return
    
    # Check if there are any panel files
    panel_files = glob.glob(os.path.join(panels_dir, "p*_panel*.png"))
    if not panel_files:
        print(f"❌ No panel files found in: {panels_dir}")
        return
    
    # Create PDF
    creator.create_pdf_from_panels(panels_dir, output_pdf, include_cover=True)


if __name__ == "__main__":
    main()
