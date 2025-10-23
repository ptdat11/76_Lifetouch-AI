import json
import os
from typing import Dict, Any
from .api_client import api_client
from .prompts import Prompts
from config import STYLE_GUIDE_PATH

class StyleManager:
    """
    Quản lý việc tạo và truy cập "Hạt giống" phong cách (Style Guide).
    Đây là bước đầu tiên và quan trọng nhất, định hình toàn bộ sản phẩm.
    """
    def __init__(self):
        self.prompts = Prompts()
        self.style_guide = None

    def generate_style_guide(self, topic: str, archetype: str) -> Dict[str, Any]:
        print("--- Generating Style Guide (The Seed)... ---")
        
        # Tải lại style guide nếu đã tồn tại để tiết kiệm chi phí
        if os.path.exists(STYLE_GUIDE_PATH):
            print(f"--- Found existing Style Guide. Loading from {STYLE_GUIDE_PATH} ---")
            with open(STYLE_GUIDE_PATH, "r", encoding="utf-8") as f:
                self.style_guide = json.load(f)
            return self.style_guide

        prompt = self.prompts.get_style_guide_prompt(topic)
        
        # Dùng model Pro để có Style Guide sâu sắc và chất lượng nhất
        self.style_guide = api_client.call_text_api("text_pro", prompt)
        
        with open(STYLE_GUIDE_PATH, "w", encoding="utf-8") as f:
            json.dump(self.style_guide, f, ensure_ascii=False, indent=2)
            
        print(f"--- Style Guide generated and saved to {STYLE_GUIDE_PATH} ---")
        return self.style_guide

    def apply_style_to_image_prompt(self, original_prompt: str) -> str:
        if not self.style_guide:
            raise Exception("Style Guide not loaded or generated.")
        
        art_style = self.style_guide.get("art_style_description", "")
        # Có thể thêm logic phức tạp hơn để trộn màu sắc, v.v.
        
        return f"{original_prompt}. Style: {art_style}"

style_manager = StyleManager()
