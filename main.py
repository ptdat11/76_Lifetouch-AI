import traceback
import os
import json
import config
from lib import prompts, api_client, asset_producer
from lib.pdf_composer import PDFComposer

def main():
    """Main execution workflow for the AI Combat Handbook."""
    print("========================================================")
    print("SỔ TAY TÁC CHIẾN AI - PHIÊN BẢN 3.0 (PUBLIC HEALTH)")
    print("========================================================")

    # --- STEP 0: SETUP ---
    print("\n[BƯỚC 0] KHỞI TẠO MÔI TRƯỜNG...")
    # Ensure output directories exist
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    os.makedirs(config.ASSETS_DIR, exist_ok=True)
    print("✅ Môi trường đã sẵn sàng.")

    # --- STEP 1: DEFINE STRATEGY (STYLE GUIDE) ---
    print("\n[BƯỚC 1] XÂY DỰNG CHIẾN LƯỢC SÁNG TẠO (STYLE GUIDE)...")
    try:
        with open(config.BRIEF_FILE, 'r', encoding='utf-8') as f:
            creative_brief = f.read()

        if os.path.exists(config.STYLE_GUIDE_FILE):
            with open(config.STYLE_GUIDE_FILE, 'r', encoding='utf-8') as f:
                style_guide = json.load(f)
            print(f"✅ Style Guide đã tồn tại và được tải từ: {config.STYLE_GUIDE_FILE}")
        else:
            style_guide_prompt = prompts.get_style_guide_prompt(creative_brief)
            # Hard-code model to 'text_pro' for high quality
            style_guide_json_str = api_client.call_text_api(style_guide_prompt, model="text_pro")
            style_guide = json.loads(style_guide_json_str)

            with open(config.STYLE_GUIDE_FILE, 'w', encoding='utf-8') as f:
                json.dump(style_guide, f, ensure_ascii=False, indent=4)

            print(f"✅ Style Guide đã được tạo và lưu tại: {config.STYLE_GUIDE_FILE}")
    except Exception as e:
        print(f"❌ Lỗi ở Bước 1: {e}")
        traceback.print_exc()
        return

    # --- STEP 2: BUILD CONTENT ARCHITECTURE ---
    print("\n[BƯỚC 2] XÂY DỰNG CẤU TRÚC NỘI DUNG (BLUEPRINT)...")
    try:
        if os.path.exists(config.BLUEPRINT_FILE):
            with open(config.BLUEPRINT_FILE, 'r', encoding='utf-8') as f:
                blueprint = json.load(f)
            print(f"✅ Blueprint nội dung đã tồn tại và được tải từ: {config.BLUEPRINT_FILE}")
        else:
            content_arch_prompt = prompts.get_content_architecture_prompt(creative_brief, json.dumps(style_guide, ensure_ascii=False))
            # Hard-code model to 'text_pro' for high quality
            blueprint_json_str = api_client.call_text_api(content_arch_prompt, model="text_pro")
            blueprint = json.loads(blueprint_json_str)

            with open(config.BLUEPRINT_FILE, 'w', encoding='utf-8') as f:
                json.dump(blueprint, f, ensure_ascii=False, indent=4)

            print(f"✅ Blueprint nội dung đã được tạo và lưu tại: {config.BLUEPRINT_FILE}")
    except Exception as e:
        print(f"❌ Lỗi ở Bước 2: {e}")
        traceback.print_exc()
        return

    # --- STEP 3: PRODUCE CREATIVE ASSETS ---
    print("\n[BƯỚC 3] SẢN XUẤT TÀI SẢN SÁNG TẠO (HÌNH ẢNH)...")
    try:
        asset_producer.produce_all_assets()
        print("✅ Toàn bộ tài sản hình ảnh đã được sản xuất.")
    except Exception as e:
        print(f"❌ Lỗi ở Bước 3: {e}")
        traceback.print_exc()
        return

    # --- STEP 4: COMPOSE & PUBLISH PDF (NEW) ---
    print("\n[BƯỚC 4] DÀN TRANG VÀ XUẤT BẢN PDF...")
    try:
        composer = PDFComposer(
            blueprint_path=config.BLUEPRINT_FILE,
            assets_dir=config.ASSETS_DIR,
            style_guide_path=config.STYLE_GUIDE_FILE,
            output_path=config.FINAL_PDF_FILE
        )
        composer.create_flyer_pdf()
        print("✅ Quá trình dàn trang tự động hoàn tất.")
    except Exception as e:
        print("\n!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(f"  MASTER WORKFLOW FAILED: {e}")
        traceback.print_exc()
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

    # --- FINAL ---
    print("\n========================================================")
    print("🚀 NHIỆM VỤ HOÀN TẤT! 🚀")
    print(f"Tờ gấp PDF sẵn sàng để in đã được tạo tại: {config.FINAL_PDF_FILE}")
    print("========================================================")

if __name__ == "__main__":
    main()
