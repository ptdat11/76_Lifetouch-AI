import json
from typing import Dict, Any
from .api_client import api_client
from .prompts import Prompts
from .style_manager import style_manager
from config import CONTENT_ARCHITECTURE_PATH

class ContentGenerator:
    def __init__(self):
        self.prompts = Prompts()

    def generate_content_architecture(self, topic: str, archetype: str) -> Dict[str, Any]:
        print("--- Generating Content Architecture (Flyer Blueprint)... ---")
        if not style_manager.style_guide:
            raise Exception("Style Guide not generated. Run StyleManager first.")
            
        prompt = self.prompts.get_content_architecture_prompt(topic, style_manager.style_guide)
        
        # Luôn dùng model Pro để có cấu trúc nội dung logic và chuyên nghiệp nhất
        content_architecture = api_client.call_text_api("text_pro", prompt)
        
        with open(CONTENT_ARCHITECTURE_PATH, "w", encoding="utf-8") as f:
            json.dump(content_architecture, f, ensure_ascii=False, indent=2)
            
        print(f"--- Content Architecture generated and saved to {CONTENT_ARCHITECTURE_PATH} ---")
        return content_architecture

content_generator = ContentGenerator()
