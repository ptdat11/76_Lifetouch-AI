import json
import os
from . import api_client
import config

def produce_all_assets():
    """
    Reads the blueprint file and generates all image assets.
    """
    print("\n--- Bắt đầu quy trình sản xuất tài sản hình ảnh ---")

    try:
        with open(config.BLUEPRINT_FILE, 'r', encoding='utf-8') as f:
            blueprint = json.load(f)
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file blueprint tại {config.BLUEPRINT_FILE}")
        return

    if not os.path.exists(config.ASSETS_DIR):
        os.makedirs(config.ASSETS_DIR)
        print(f"Đã tạo thư mục tài sản: {config.ASSETS_DIR}")

    style_guide_str = ""
    if os.path.exists(config.STYLE_GUIDE_FILE):
        with open(config.STYLE_GUIDE_FILE, 'r', encoding='utf-8') as f:
            style_guide = json.load(f)
            style_guide_str = style_guide.get("art_style_description", "")

    for panel in blueprint.get('panels', []):
        panel_id = panel.get('panel_id')
        image_brief = panel.get('image_brief')

        if not panel_id or not image_brief:
            print(f"Cảnh báo: Bỏ qua panel bị thiếu 'panel_id' hoặc 'image_brief'.")
            continue

        print(f"\nĐang tạo hình ảnh cho Mặt số {panel_id}...")

        # Nâng cao prompt hình ảnh bằng cách thêm style guide
        enhanced_prompt = f"{image_brief}. Phong cách nghệ thuật: {style_guide_str}"

        try:
            # Yêu cầu kích thước dọc phù hợp với tờ gấp
            image_data = api_client.call_image_api(enhanced_prompt, size="768x1344")
            
            image_filename = f"panel_{panel_id}_image.png"
            image_path = os.path.join(config.ASSETS_DIR, image_filename)
            
            with open(image_path, 'wb') as img_file:
                img_file.write(image_data)
            
            print(f"✅ Đã lưu thành công: {image_path}")

        except Exception as e:
            print(f"❌ Lỗi khi tạo hình ảnh cho Mặt số {panel_id}: {e}")

    print("\n--- Hoàn tất quy trình sản xuất tài sản hình ảnh ---")
