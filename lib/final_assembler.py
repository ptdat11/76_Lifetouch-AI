# lib/final_assembler.py
# MODULE MỚI: Tự động lắp ráp tờ gấp từ blueprint và assets.

import json
from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

# --- CONSTANTS ---
# Kích thước A4 theo chiều ngang (landscape) cho tờ gấp ba
# A4: 29.7cm x 21cm. Tại 300 DPI: (3508, 2480) pixels
A4_LANDSCAPE_WIDTH = 3508
A4_LANDSCAPE_HEIGHT = 2480
DPI = 300

# Mỗi panel chiếm 1/3 chiều rộng
PANEL_WIDTH = A4_LANDSCAPE_WIDTH // 3  # ~1169 pixels
PANEL_HEIGHT = A4_LANDSCAPE_HEIGHT     # 2480 pixels

# Màu sắc và Font (Sử dụng font mặc định của Pillow, nên thay bằng file .ttf trong thực tế)
BACKGROUND_COLOR = (255, 255, 255)
TEXT_COLOR = (0, 0, 0)
TITLE_COLOR = (255, 255, 255)

try:
    # Trong môi trường sản xuất, nên cung cấp một file font .ttf
    # Ví dụ: FONT_TITLE = ImageFont.truetype("path/to/your/ArialBold.ttf", size=120)
    FONT_TITLE = ImageFont.truetype("arialbd.ttf", size=100)
    FONT_BODY = ImageFont.truetype("arial.ttf", size=60)
except IOError:
    print("Cảnh báo: Không tìm thấy font Arial. Sử dụng font mặc định của Pillow.")
    FONT_TITLE = ImageFont.load_default()
    FONT_BODY = ImageFont.load_default()

def draw_text_on_panel(draw, panel_data, panel_box):
    """Vẽ text (title, body) vào một panel, tự động xuống dòng."""
    x_start, y_start, x_end, y_end = panel_box
    padding = 80  # Khoảng cách lề

    # Vị trí bắt đầu vẽ text
    current_y = y_start + padding

    # Vẽ Title
    title = panel_data.get('content', {}).get('title', '')
    if title:
        title_lines = textwrap.wrap(title, width=25)
        for line in title_lines:
            # Thêm background mờ cho title để dễ đọc
            text_bbox = draw.textbbox((0,0), line, font=FONT_TITLE)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            rect_start = (x_start + padding - 10, current_y - 10)
            rect_end = (x_start + padding + text_width + 10, current_y + text_height + 10)
            draw.rectangle([rect_start, rect_end], fill=(0,0,0,128)) # Hộp đen bán trong suốt
            draw.text((x_start + padding, current_y), line, font=FONT_TITLE, fill=TITLE_COLOR)
            current_y += 110 # Line height for title
        current_y += 50 # Space after title

    # Vẽ Body
    body = panel_data.get('content', {}).get('body', '')
    if body:
        body_lines = textwrap.wrap(body.replace('\n', '\n\n'), width=45)
        for line in body_lines:
            draw.text((x_start + padding, current_y), line, font=FONT_BODY, fill=TEXT_COLOR)
            current_y += 70 # Line height for body

def assemble_flyer(blueprint_path="flyer_blueprint.json", assets_dir="assets", output_dir="."):
    """
    Lắp ráp 2 mặt của tờ gấp từ blueprint và các file ảnh đã tạo.
    """
    print("Bắt đầu quá trình lắp ráp sản phẩm cuối cùng...")

    with open(blueprint_path, 'r', encoding='utf-8') as f:
        blueprint = json.load(f)
    
    pages_data = {p['page_number']: p for p in blueprint.get('pages', [])}

    # Tạo 2 ảnh cho 2 mặt của tờ gấp
    outside_image = Image.new('RGBA', (A4_LANDSCAPE_WIDTH, A4_LANDSCAPE_HEIGHT), BACKGROUND_COLOR)
    inside_image = Image.new('RGBA', (A4_LANDSCAPE_WIDTH, A4_LANDSCAPE_HEIGHT), BACKGROUND_COLOR)

    draw_outside = ImageDraw.Draw(outside_image, 'RGBA')
    draw_inside = ImageDraw.Draw(inside_image, 'RGBA')

    layout = {
        'outside': [
            {'page_num': 5, 'panel_index': 0}, 
            {'page_num': 6, 'panel_index': 1}, 
            {'page_num': 1, 'panel_index': 2}  
        ],
        'inside': [
            {'page_num': 2, 'panel_index': 0}, 
            {'page_num': 3, 'panel_index': 1}, 
            {'page_num': 4, 'panel_index': 2}  
        ]
    }

    for side, panels in layout.items():
        target_image = outside_image if side == 'outside' else inside_image
        target_draw = draw_outside if side == 'outside' else draw_inside

        for panel_info in panels:
            page_num = panel_info['page_num']
            panel_index = panel_info['panel_index']
            
            panel_data = pages_data.get(page_num)
            if not panel_data:
                print(f"Lỗi: Không tìm thấy dữ liệu cho trang {page_num}")
                continue

            asset_path = os.path.join(assets_dir, f"page_{page_num}.png")
            if os.path.exists(asset_path):
                asset_img = Image.open(asset_path).convert("RGBA")
                img_width, img_height = asset_img.size
                panel_aspect = PANEL_WIDTH / PANEL_HEIGHT
                img_aspect = img_width / img_height

                if img_aspect > panel_aspect:
                    new_width = int(panel_aspect * img_height)
                    offset = (img_width - new_width) / 2
                    asset_img = asset_img.crop((offset, 0, img_width - offset, img_height))
                else:
                    new_height = int(img_width / panel_aspect)
                    offset = (img_height - new_height) / 2
                    asset_img = asset_img.crop((0, offset, img_width, img_height - offset))
                
                asset_img = asset_img.resize((PANEL_WIDTH, PANEL_HEIGHT), Image.LANCZOS)
                paste_x = panel_index * PANEL_WIDTH
                target_image.paste(asset_img, (paste_x, 0), asset_img)
            else:
                print(f"Cảnh báo: Không tìm thấy file ảnh {asset_path}")

            panel_box = (panel_index * PANEL_WIDTH, 0, (panel_index + 1) * PANEL_WIDTH, PANEL_HEIGHT)
            draw_text_on_panel(target_draw, panel_data, panel_box)

    # Chuyển đổi sang RGB trước khi lưu JPEG
    outside_image_rgb = outside_image.convert('RGB')
    inside_image_rgb = inside_image.convert('RGB')

    outside_path = os.path.join(output_dir, "final_flyer_outside.jpg")
    inside_path = os.path.join(output_dir, "final_flyer_inside.jpg")
    
    outside_image_rgb.save(outside_path, "JPEG", quality=95, dpi=(DPI, DPI))
    inside_image_rgb.save(inside_path, "JPEG", quality=95, dpi=(DPI, DPI))

    print(f"Hoàn tất! Sản phẩm đã được lưu tại:")
    print(f"- {outside_path}")
    print(f"- {inside_path}")
