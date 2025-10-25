#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import white, black, red
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from PyPDF2 import PdfReader, PdfWriter
from io import BytesIO
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Arial', '/System/Library/Fonts/Supplemental/Arial.ttf'))


class ComicDialogueAdder:
    def __init__(self):
        self.a4_width, self.a4_height = A4
        self.margin = 10 * mm
        
    def parse_dialogues(self, dialogue_file):
        """Parse dialogues from comic_dialogue_and_prompts.txt"""
        with open(dialogue_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        dialogues = {}
        
        # Parse page dialogues
        page_patterns = [
            (2, [
                r"P1: Narration: \"([^\"]+)\"",
                r"P2: An: \"([^\"]+)\" — Ông: \"([^\"]+)\"",
                r"P3: Narration: \"([^\"]+)\""
            ]),
            (3, [
                r"P1: ([^.]+)\.",
                r"P2: ([^.]+)\.",
                r"P3: ([^.]+)\."
            ]),
            (4, [
                r"P1: ([^.]+)\.",
                r"P2: ([^.]+)\.",
                r"P3: ([^.]+)\.",
                r"P4: ([^.]+)\."
            ]),
            (5, [
                r"P1: ([^.]+)\.",
                r"P2: ([^.]+)\.",
                r"P3: ([^.]+)\.",
                r"P4: ([^.]+)\."
            ]),
            (6, [
                r"P1: ([^.]+)\.",
                r"P2: ([^.]+)\.",
                r"P3: ([^.]+)\."
            ]),
            (7, [
                r"P1: An viết nhật ký: \"([^\"]+)\"",
                r"P2: ([^.]+)\.",
                r"P3: ([^.]+)\."
            ])
        ]
        
        # Extract dialogues based on the structure in the file
        dialogues = {
    # Trang 1 là trang bìa, không có hội thoại
    2: [
        "Ông Lâm nhẹ nhàng mở hộp kỷ vật bằng gỗ, bên trong là tấm huân chương và bức ảnh xưa.",
        "An: \"Thích quá! Trong này có gì vậy ông?\"\nÔng Lâm: \"Đây là ký ức của ông, cháu ạ. Ký ức về ngày Độc lập đầu tiên...\"",
        "An: \"Thành phố mình hôm nay đẹp quá ông nhỉ!\"\nÔng Lâm: \"80 năm rồi... Vẫn vẹn nguyên niềm vui như thế.\""
    ],
    3: [
        "Trên TV, đồng bào vùng cao Hà Giang rực rỡ trong trang phục truyền thống, múa hát mừng ngày lễ.",
        "Hình ảnh chuyển tới các chiến sĩ hải quân trang nghiêm làm lễ chào cờ tại cột mốc chủ quyền Trường Sa.",
        "An: \"Ông ơi, ở đâu mọi người cũng mừng lễ lớn như ở đây ạ?\"\nÔng Lâm: \"Độc lập là của chung, cháu ạ. Từ núi cao đến biển đảo, trái tim người Việt Nam đều chung một nhịp đập.\""
    ],
    4: [
        "Hai ông cháu cùng nhiều người khác tham gia ngày hội 'Tết trồng cây' đầy ý nghĩa.",
        "Ông Lâm: \"Cháu giữ nhẹ thôi, phải chăm sóc, nâng niu như một mầm non vậy.\"\nAn: \"Vâng ạ!\"",
        "Hai đôi bàn tay, một già một trẻ, cùng nhau vun đất cho tương lai.",
        "An: \"Ông xem này! Cháu mong cái cây này sẽ lớn thật nhanh, thật khỏe mạnh, giống như đất nước mình vậy!\""
    ],
    5: [
        "Bầu trời đêm rực sáng với màn trình diễn drone nghệ thuật, xếp thành hình bản đồ Việt Nam.",
        "An: \"Đẹp quá ông ơi! Tuyệt vời quá!\"\nÔng Lâm: \"Đất nước mình bây giờ thật rực rỡ, phải không cháu?\"",
        "Những chùm pháo hoa bừng sáng, khép lại một đêm hội non sông trọn vẹn."
    ],
    6: [
        "An cẩn thận viết vào nhật ký: \"Di sản không chỉ là để tưởng nhớ, mà là để tiếp nối...\"",
        "An: \"Ông ạ, cháu đã hiểu. Độc lập là mỗi cái cây được trồng, mỗi nụ cười hạnh phúc...\"\nÔng Lâm: \"Đúng vậy, cháu gái. Di sản của các cháu, chính là làm cho màu xanh phủ kín non sông.\""
    ]
    # Trang 7 là trang credits, không có hội thoại
}
        
        return dialogues
    
    def create_speech_bubble(self, canvas_obj, text, x, y, width=200, height=60, bubble_type="speech"):
        """Create a speech bubble with text"""
        # Speech bubble background
        if bubble_type == "speech":
            canvas_obj.setFillColor(white)
            canvas_obj.setStrokeColor(black)
            canvas_obj.setLineWidth(2)
            # Rounded rectangle for speech bubble
            canvas_obj.roundRect(x, y, width, height, 15, fill=1, stroke=1)
        elif bubble_type == "narration":
            canvas_obj.setFillColor(white)
            canvas_obj.setStrokeColor(red)
            canvas_obj.setLineWidth(1)
            # Rectangle for narration
            canvas_obj.rect(x, y, width, height, fill=1, stroke=1)
        
        # Text inside bubble
        canvas_obj.setFillColor(black)
        canvas_obj.setFont("Arial", 10)
        
        # Word wrap text
        lines = self.wrap_text(text, width - 20)
        line_height = 12
        start_y = y + height - 15
        
        for i, line in enumerate(lines):
            text_y = start_y - (i * line_height)
            if text_y > y:  # Only draw if within bubble
                canvas_obj.drawString(x + 10, text_y, line)
    
    def wrap_text(self, text, max_width):
        """Simple text wrapping"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            # Rough estimation (7 pixels per character)
            if len(test_line) * 7 < max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines
    
    def create_text_overlay(self, page_num, dialogues):
        """Create a transparent overlay with dialogues for a specific page"""
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        
        if page_num not in dialogues:
            c.showPage()
            c.save()
            buffer.seek(0)
            return buffer
        
        page_dialogues = dialogues[page_num]
        
        # Position speech bubbles based on panel layout
        if page_num == 2:  # 3 panels vertical
            positions = [
                (50, 1200, "narration"),   # Top panel
                (300, 800, "speech"),      # Middle panel  
                (50, 400, "narration")     # Bottom panel
            ]
        elif page_num == 3:  # 3 panels vertical
            positions = [
                (50, 1200, "narration"),
                (50, 800, "narration"),
                (50, 400, "narration")
            ]
        elif page_num == 4:  # 3 panels vertical
            positions = [
                (50, 1200, "narration"),
                (50, 800, "narration"),
                (50, 400, "narration")
            ]
        elif page_num == 5:  # 1 panel full page
            positions = [
                (50, 1200, "narration")
            ]
        elif page_num == 6:  # 3 panels vertical
            positions = [
                (50, 1200, "narration"),
                (50, 800, "narration"),
                (50, 400, "narration")
            ]
        elif page_num == 7:  # 2 panels vertical
            positions = [
                (300, 1000, "speech"),     # Top panel
                (50, 500, "narration")     # Bottom panel
            ]
        else:
            positions = [(50, 1200, "narration")]
        
        # Add dialogues to overlay
        for i, dialogue in enumerate(page_dialogues):
            if i < len(positions):
                x, y, bubble_type = positions[i]
                
                # Adjust bubble size based on text length
                text_length = len(dialogue)
                width = min(max(200, text_length * 4), 400)
                height = max(60, len(dialogue.split('\n')) * 20 + 20)
                
                self.create_speech_bubble(c, dialogue, x, y, width, height, bubble_type)
        
        c.showPage()
        c.save()
        buffer.seek(0)
        return buffer
    
    def add_dialogues_to_pdf(self, input_pdf, dialogue_file, output_pdf):
        """Add dialogues to existing PDF"""
        print(f"\n{'='*70}")
        print(f"📝 ADDING DIALOGUES TO COMIC PDF")
        print(f"{'='*70}")
        print(f"📖 Input PDF: {input_pdf}")
        print(f"💬 Dialogue file: {dialogue_file}")
        print(f"📄 Output PDF: {output_pdf}")
        print(f"{'='*70}\n")
        
        # Parse dialogues
        dialogues = self.parse_dialogues(dialogue_file)
        
        # Read existing PDF
        with open(input_pdf, 'rb') as file:
            reader = PdfReader(file)
            writer = PdfWriter()
            
            total_pages = len(reader.pages)
            print(f"📊 Processing {total_pages} pages...")
            
            for page_num in range(total_pages):
                page = reader.pages[page_num]
                
                # Skip cover page (page 0)
                if page_num == 0:
                    print(f"  📖 Page {page_num + 1}: Cover (no dialogue)")
                    writer.add_page(page)
                    continue
                
                # Check if this page has dialogues
                # PDF page mapping: Page 1=Cover, Page 2=Story page 1, etc.
                # Dialogue mapping: Page 2=TRANG 2, Page 3=TRANG 3, etc.
                actual_page_num = page_num + 1  # Adjust for our page numbering
                
                if actual_page_num in dialogues:
                    print(f"  💬 Page {page_num + 1}: Adding {len(dialogues[actual_page_num])} dialogues...")
                    
                    # Create text overlay
                    overlay_buffer = self.create_text_overlay(actual_page_num, dialogues)
                    overlay_reader = PdfReader(overlay_buffer)
                    overlay_page = overlay_reader.pages[0]
                    
                    # Merge overlay with original page
                    page.merge_page(overlay_page)
                    writer.add_page(page)
                else:
                    print(f"  📖 Page {page_num + 1}: No dialogue")
                    writer.add_page(page)
            
            # Save new PDF
            with open(output_pdf, 'wb') as output_file:
                writer.write(output_file)
        
        print(f"\n{'='*70}")
        print(f"✅ DIALOGUES ADDED SUCCESSFULLY!")
        print(f"📄 Output file: {output_pdf}")
        print(f"💬 Total dialogues added: {sum(len(d) for d in dialogues.values())}")
        print(f"{'='*70}\n")


def main():
    adder = ComicDialogueAdder()
    
    # File paths
    input_pdf = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/comic/Hanh_Trinh_80_Nam_Comic.pdf"
    dialogue_file = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/comic/advanced/comic_dialogue_and_prompts.txt"
    output_pdf = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/comic/Hanh_Trinh_80_Nam_Comic_With_Dialogues.pdf"
    
    # Check if files exist
    if not os.path.exists(input_pdf):
        print(f"❌ Input PDF not found: {input_pdf}")
        return
    
    if not os.path.exists(dialogue_file):
        print(f"❌ Dialogue file not found: {dialogue_file}")
        return
    
    # Add dialogues to PDF
    adder.add_dialogues_to_pdf(input_pdf, dialogue_file, output_pdf)


if __name__ == "__main__":
    main()
