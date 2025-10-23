import requests
import config
import time
import random
import base64
from ..config import API_KEY

# ==============================================================================
# MOCK API CLIENT
# ==============================================================================
# This module simulates calls to external AI APIs for text and image generation.
# In a real implementation, you would replace these mock functions with actual
# API calls to services like OpenAI, Google AI, Midjourney, etc.
# ==============================================================================

def call_text_api(prompt, model="text_pro"):
    """Simulates a call to a powerful text generation API."""
    print(f"\n🤖 Calling Text API (Model: {model}) with a prompt of {len(prompt)} chars...")
    # In a real scenario, this would be the request payload
    # headers = {"Authorization": f"Bearer {config.API_KEY}"}
    # body = {"prompt": prompt, "model": model, "max_tokens": 2048}
    # response = requests.post(config.TEXT_API_URL, headers=headers, json=body)
    # if response.status_code != 200:
    #     raise Exception(f"API Error: {response.text}")
    # return response.json()['choices'][0]['text']

    # --- MOCK RESPONSE --- 
    time.sleep(1) # Simulate network latency
    # This mock response simulates the JSON structure we need.
    if "style_guide" in prompt.lower():
        return '''
        {
            "theme": "Thức Tỉnh Và Hy Vọng: Con Đường Trở Về",
            "color_palette": {
                "primary": "#0D2C54",
                "secondary": "#F1F1F1",
                "accent": "#FF9900",
                "text_dark": "#212121",
                "text_light": "#FFFFFF"
            },
            "typography": {
                "headline_font": "Roboto Condensed Bold",
                "body_font": "Roboto Regular"
            },
            "art_style_description": "Phong cách đồ họa bán tả thực, sử dụng hình ảnh ẩn dụ mạnh như sợi dây đứt, chiếc lồng chim vỡ, hoặc mầm cây vươn lên từ vùng đất khô cằn để truyền tải thông điệp về sự nguy hiểm của chất kích thích và niềm hy vọng vào sự phục hồi. Kết hợp giữa nhiếp ảnh giàu cảm xúc và các yếu tố đồ họa vector tối giản, sắc nét."
        }
        '''
    else:
        return '''
        {
            "title": "Đừng Để Chất Kích Thích Viết Nên Hồi Kết Của Bạn",
            "panels": [
                {
                    "panel_id": 1,
                    "panel_name": "Bìa trước - Gây chú ý",
                    "title": "Chuyến đi này... sẽ đưa bạn về đâu?",
                    "content_points": [
                        "Một câu hỏi nhức nhối đặt trên nền hình ảnh ẩn dụ về một con đường vô định."
                    ],
                    "image_brief": "Một hình ảnh ấn tượng và tối giản. Một người trẻ tuổi đứng ở ngã ba đường, một con đường mờ ảo, nguy hiểm, con đường còn lại sáng sủa và rõ ràng. Phong cách bán tả thực, màu sắc u ám nhưng có một tia sáng hy vọng. Không có văn bản trong hình."
                },
                {
                    "panel_id": 2,
                    "panel_name": "Mặt gập vào - Giới thiệu vấn đề",
                    "title": "Những Con Số Không Biết Nói Dối",
                    "content_points": [
                        "Mỗi năm, hàng ngàn gia đình tan vỡ vì chất kích thích.",
                        "Tuổi thọ trung bình của người nghiện giảm từ 10-20 năm.",
                        "90% các vụ phạm pháp hình sự có liên quan đến người sử dụng ma túy."
                    ],
                    "image_brief": "Đồ họa thông tin (infographic) tối giản nhưng tác động mạnh. Sử dụng các biểu tượng như trái tim tan vỡ, đồng hồ cát vỡ vụn để minh họa cho các con số thống kê. Tông màu xám và xanh đậm chủ đạo."
                },
                {
                    "panel_id": 3,
                    "panel_name": "Mặt trong 1 - Tác hại thể chất & tinh thần",
                    "title": "Cơ Thể Tàn Phai, Tinh Thần Suy Sụp",
                    "content_points": [
                        "Não bộ tổn thương vĩnh viễn, mất khả năng kiểm soát.",
                        "Gan, thận, tim mạch bị hủy hoại.",
                        "Rối loạn lo âu, trầm cảm, hoang tưởng và ảo giác."
                    ],
                    "image_brief": "Hình ảnh ẩn dụ mạnh mẽ: một bộ não người đang bị những sợi dây gai quấn chặt, hoặc một cái cây xanh tươi đang dần khô héo từ gốc. Thể hiện sự tàn phá từ bên trong."
                },
                {
                    "panel_id": 4,
                    "panel_name": "Mặt trong 2 - Tác hại gia đình & xã hội",
                    "title": "Khi Bạn Gục Ngã, Cả Thế Giới Quanh Bạn Đều Đau",
                    "content_points": [
                        "Gánh nặng tài chính, kiệt quệ tình cảm cho người thân.",
                        "Mất kết nối với bạn bè, đồng nghiệp và cộng đồng.",
                        "Nguy cơ vướng vào vòng lao lý, đánh mất tương lai."
                    ],
                    "image_brief": "Một hình ảnh cảm xúc: bóng của một gia đình hạnh phúc đang đổ dài trên tường, nhưng hình thật là một người đang ngồi co ro một mình trong góc tối. Thể hiện sự cô lập và nỗi đau của người thân."
                },
                {
                    "panel_id": 5,
                    "panel_name": "Mặt trong 3 - Giải pháp & Hy vọng",
                    "title": "Vẫn Có Một Lối Về...",
                    "content_points": [
                        "Sự giúp đỡ luôn sẵn sàng. Đừng ngần ngại tìm kiếm.",
                        "Cai nghiện là một hành trình, không phải một cuộc chiến đơn độc.",
                        "Đường dây nóng hỗ trợ (24/7): 1900.XXXX",
                        "Trung tâm tư vấn cộng đồng: [Địa chỉ/Website]"
                    ],
                    "image_brief": "Hình ảnh một bàn tay đưa ra từ ánh sáng để nắm lấy một bàn tay khác đang ở trong bóng tối. Màu sắc chuyển dần từ tối sang sáng, với màu cam/vàng của hy vọng. Có thể thêm văn bản tiếng Việt trên ảnh: 'Luôn Có Lối Thoát'."
                },
                {
                    "panel_id": 6,
                    "panel_name": "Bìa sau - Kêu gọi hành động",
                    "title": "Chọn Sự Sống. Chọn Tương Lai.",
                    "content_points": [
                        "Hãy hành động trước khi quá muộn.",
                        "Chia sẻ tờ gấp này để cứu lấy một cuộc đời.",
                        "Thông tin đơn vị thực hiện: Ban Chỉ đạo Chiến dịch Cộng đồng 2025."
                    ],
                    "image_brief": "Một hình ảnh đơn giản nhưng mạnh mẽ: một mầm cây xanh đang nảy mầm từ một vùng đất khô cằn, nứt nẻ. Phía dưới có không gian trống để đặt logo của ban ngành và mã QR."
                }
            ]
        }
        '''

# def _call_image_api(prompt, size="1024x1024"):
#     model_name = MODELS["image"]
#     payload = {"model": model_name, "prompt": prompt, "response_format": "b64_json", "size": size}
    
#     print(f"--- [API Call] Calling Image Model: {model_name} ---")
#     response_data = _make_request(payload, endpoint="https://api.thucchien.ai/images/generations")
#     # self._track_cost(model_name, response_data)

#     try:
#         b64_string = response_data['data'][0]['b64_json']
#         return base64.b64decode(b64_string)
#     except (KeyError, IndexError) as e:
#         print(f"!!! Error parsing image data: {e}")
#         raise ValueError("Failed to get base64 image from API response.")
    

# def _make_request(self, payload, endpoint: str, retries: int = 3):
#     for attempt in range(retries):
#         try:
#             start_time = time.time()
#             response = requests.post(endpoint, headers=self.headers, json=payload, timeout=180)
#             response.raise_for_status()
#             end_time = time.time()
#             print(f"--- API Call successful ({end_time - start_time:.2f}s) ---")
#             return response.json()
#         except requests.exceptions.RequestException as e:
#             print(f"!!! API Error (Attempt {attempt + 1}/{retries}): {e}")
#             if attempt == retries - 1:
#                 raise
#             time.sleep(2 ** attempt) # Exponential backoff
#     return {}

from openai import OpenAI
BASE_URL = "https://api.thucchien.ai"
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
MODEL_IMAGE = "imagen-4"
def call_image_api(prompt, size):
    """
    Hàm 'vẽ hình' nhanh.
    Sửa lỗi: Xóa 'response_format', vì API không hỗ trợ
    parameter này, nhưng vẫn kiểm tra cả 'url' và 'b64_json'.
    """
    print(f"Đang gọi {MODEL_IMAGE}...")
    try:
        # Gửi yêu cầu (KHÔNG CÓ response_format)
        response = client.images.generate(
            model=MODEL_IMAGE,
            prompt=prompt,
            n=1,
            size=size
            # <-- Đã XÓA response_format="b64_json"
        )
        
        # Kiểm tra xem API trả về 'url' hay 'b64_json'
        if response.data[0].url:
            # Trường hợp 1: API trả về URL (Giống OpenAI chuẩn)
            print("✅ API trả về URL. Đang hiển thị...")
            image_url = response.data[0].url
            # display(Image(url=image_url))
            
        elif response.data[0].b64_json:
            # Trường hợp 2: API trả về B64_JSON (Giống curl mẫu của BTC)
            print("✅ API trả về B64_JSON. Đang giải mã...")
            b64_string = response.data[0].b64_json
            
            # Giải mã (decode) chuỗi Base64 để lấy dữ liệu ảnh (bytes)
            image_bytes = base64.b64decode(b64_string)
            
            # Lưu file tạm thời để hiển thị trong Colab
            output_filename = "generated_image.png"
            with open(output_filename, "wb") as f:
                f.write(image_bytes)
                
            print(f"✅ Đã tạo ảnh và lưu vào {output_filename}")
            
            # Hiển thị file đã lưu (không dùng url=)
            # display(Image(filename=output_filename))
            return image_bytes
        
        else:
            print("🟥 LỖI: API không trả về 'url' hay 'b64_json'.")
            print("Dữ liệu phản hồi:", response.data[0])
            raise ValueError("API did not return 'url' or 'b64_json'.")

    except Exception as e:
        print(f"🟥 LỖI: {e}")
        raise e
