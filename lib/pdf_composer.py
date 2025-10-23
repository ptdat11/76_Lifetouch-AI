import json
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from PIL import Image

class PDFComposer:
    def __init__(self, blueprint_path, assets_dir, style_guide_path, output_path):
        self.blueprint_path = blueprint_path
        self.assets_dir = assets_dir
        self.style_guide_path = style_guide_path
        self.output_path = output_path
        self.blueprint = self._load_json(self.blueprint_path)
        self.style_guide = self._load_json(self.style_guide_path)
        self.width, self.height = A4 # A4 is landscape (height, width)
        self.panel_width = self.width / 3
        self.margin = 10 * mm

        # Register fonts (use fallback if not found)
        try:
            pdfmetrics.registerFont(TTFont('Roboto-Regular', 'Roboto-Regular.ttf'))
            pdfmetrics.registerFont(TTFont('Roboto-Bold', 'Roboto-Bold.ttf'))
            self.body_font = 'Roboto-Regular'
            self.headline_font = 'Roboto-Bold'
        except:
            print("Cảnh báo: Không tìm thấy font Roboto. Sử dụng Helvetica mặc định.")
            self.body_font = 'Helvetica'
            self.headline_font = 'Helvetica-Bold'

    def _load_json(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _setup_styles(self):
        styles = getSampleStyleSheet()
        style_body = styles['BodyText']
        style_body.fontName = self.body_font
        style_body.fontSize = 10
        style_body.leading = 14
        style_body.textColor = HexColor(self.style_guide['color_palette']['text_dark'])

        style_headline = styles['h2']
        style_headline.fontName = self.headline_font
        style_headline.fontSize = 16
        style_headline.leading = 20
        style_headline.textColor = HexColor(self.style_guide['color_palette']['primary'])
        return style_body, style_headline

    def _draw_panel(self, c, panel_data, x_offset, styles):
        style_body, style_headline = styles
        content_width = self.panel_width - (2 * self.margin)
        y_pos = self.height - self.margin

        # Draw Image
        image_path = os.path.join(self.assets_dir, f"panel_{panel_data['panel_id']}_image.png")
        if os.path.exists(image_path):
            try:
                img = Image.open(image_path)
                img_w, img_h = img.size
                aspect = img_h / float(img_w)
                img_draw_width = content_width
                img_draw_height = img_draw_width * aspect
                c.drawImage(image_path, x_offset + self.margin, y_pos - img_draw_height, width=img_draw_width, height=img_draw_height, mask='auto')
                y_pos -= (img_draw_height + 5 * mm)
            except Exception as e:
                print(f"Lỗi khi vẽ ảnh {image_path}: {e}")

        # Draw Title
        title = Paragraph(panel_data['title'], style_headline)
        w, h = title.wrapOn(c, content_width, self.height)
        title.drawOn(c, x_offset + self.margin, y_pos - h)
        y_pos -= (h + 3 * mm)

        # Draw Content Points
        for point in panel_data['content_points']:
            content = Paragraph(f"• {point}", style_body)
            w, h = content.wrapOn(c, content_width, self.height)
            if y_pos - h < self.margin:
                print("Cảnh báo: Nội dung tràn ra ngoài panel.")
                break
            content.drawOn(c, x_offset + self.margin, y_pos - h)
            y_pos -= (h + 1.5 * mm)

    def create_flyer_pdf(self):
        c = canvas.Canvas(self.output_path, pagesize=(self.width, self.height))
        styles = self._setup_styles()
        panels = {p['panel_id']: p for p in self.blueprint['panels']}

        # Page 1: Outside (Panel 6, 5, 1 as per directive)
        print("Đang dàn trang PDF - Trang 1 (Mặt ngoài)")
        # Left panel: Panel 6 (Back Cover)
        if 6 in panels: self._draw_panel(c, panels[6], 0, styles)
        # Middle panel: Panel 5 (Inner Flap)
        if 5 in panels: self._draw_panel(c, panels[5], self.panel_width, styles)
        # Right panel: Panel 1 (Front Cover)
        if 1 in panels: self._draw_panel(c, panels[1], self.panel_width * 2, styles)
        c.showPage()

        # Page 2: Inside (Panel 2, 3, 4)
        print("Đang dàn trang PDF - Trang 2 (Mặt trong)")
        # Left panel: Panel 2
        if 2 in panels: self._draw_panel(c, panels[2], 0, styles)
        # Middle panel: Panel 3
        if 3 in panels: self._draw_panel(c, panels[3], self.panel_width, styles)
        # Right panel: Panel 4
        if 4 in panels: self._draw_panel(c, panels[4], self.panel_width * 2, styles)
        
        c.save()
        print(f"\n✅ PDF đã được tạo thành công tại: {self.output_path}")
