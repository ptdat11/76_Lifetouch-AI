def get_style_guide_prompt(creative_brief):
    """
    Generates the prompt for creating the project's Style Guide.
    Persona: Creative Director for public health campaigns.
    """
    prompt = f"""\
    **Persona:** Bạn là Giám đốc Sáng tạo chuyên về các chiến dịch truyền thông y tế cộng đồng, có kinh nghiệm sâu sắc trong việc tạo ra các sản phẩm truyền thông có tác động mạnh, giàu cảm xúc và mang tính giáo dục cao.

    **Nhiệm vụ:** Dựa trên đề bài dưới đây, hãy tạo một bản "Style Guide" dưới dạng JSON. Style guide này sẽ là kim chỉ nam cho toàn bộ quá trình thiết kế tờ gấp.

    **Đề bài:**
    --- START OF BRIEF ---
    {creative_brief}
    --- END OF BRIEF ---

    **Yêu cầu đối với Style Guide (JSON Output):**

    1.  **`theme` (string):** Đề xuất một chủ đề/slogan chính cho chiến dịch, phải ngắn gọn, mạnh mẽ, và mang tính hy vọng. Ví dụ: "Thức Tỉnh Trước Khi Quá Muộn" hoặc "Chọn Sự Sống, Đừng Chọn Lãng Quên".
    2.  **`color_palette` (object):** Đề xuất một bảng màu chuyên nghiệp:
        *   `primary`: Một màu chủ đạo, nghiêm túc (ví dụ: xanh đậm, xanh navy).
        *   `secondary`: Một màu phụ, trung tính (ví dụ: xám nhạt, trắng kem).
        *   `accent`: Một màu nhấn để thể hiện sự cảnh báo hoặc hy vọng (ví dụ: cam sáng, vàng tươi).
        *   `text_dark`: Màu chữ trên nền sáng.
        *   `text_light`: Màu chữ trên nền tối.
    3.  **`typography` (object):** Đề xuất cặp phông chữ (sử dụng các phông chữ phổ biến, dễ đọc):
        *   `headline_font`: Phông chữ cho tiêu đề, cần mạnh mẽ, rõ ràng.
        *   `body_font`: Phông chữ cho nội dung, cần dễ đọc, chân phương.
    4.  **`art_style_description` (string):** Mô tả chi tiết phong cách nghệ thuật cho hình ảnh. Yêu cầu phong cách phải:
        *   Sử dụng hình ảnh ẩn dụ, giàu cảm xúc, tránh hình ảnh bạo lực hoặc ghê rợn trực diện.
        *   Kết hợp giữa nhiếp ảnh và đồ họa vector để tạo chiều sâu.
        *   Ví dụ mô tả: "Phong cách đồ họa bán tả thực, sử dụng hình ảnh ẩn dụ mạnh như sợi dây đứt, chiếc lồng chim vỡ, hoặc mầm cây vươn lên từ vùng đất khô cằn để truyền tải thông điệp về sự nguy hiểm của chất kích thích và niềm hy vọng vào sự phục hồi. Kết hợp giữa nhiếp ảnh giàu cảm xúc và các yếu tố đồ họa vector tối giản, sắc nét."

    **QUAN TRỌNG:** Chỉ trả về một đối tượng JSON hợp lệ, không có bất kỳ văn bản giải thích nào khác.
    """
    return prompt

def get_content_architecture_prompt(creative_brief, style_guide):
    """
    Generates the prompt for creating the flyer's content architecture.
    Persona: Content Strategist for Public Health NGOs.
    """
    prompt = f"""\
    **Persona:** Bạn là một Chuyên gia Xây dựng Nội dung cho các Tổ c.hức Phi chính phủ về Sức khỏe Cộng đồng. Công việc của bạn là cấu trúc thông điệp một cách logic, khoa học và có tác động tâm lý mạnh mẽ nhất để thay đổi nhận thức và hành vi.

    **Nhiệm vụ:** Dựa trên Đề bài và Style Guide đã được duyệt, hãy xây dựng cấu trúc nội dung chi tiết cho một tờ gấp A4 gấp ba (6 mặt) dưới dạng một đối tượng JSON duy nhất.

    **Đề bài:**
    --- START OF BRIEF ---
    {creative_brief}
    --- END OF BRIEF ---

    **Style Guide:**
    --- START OF STYLE GUIDE ---
    {style_guide}
    --- END OF STYLE GUIDE ---

    **Chain-of-Thought (Luồng tư duy bắt buộc):** Hãy tuân thủ nghiêm ngặt hành trình tâm lý 6 mặt sau đây để cấu trúc nội dung:
    1.  **Mặt 1 (Bìa trước):** Gây sốc nhẹ, đặt câu hỏi nhức nhối để thu hút sự chú ý ngay lập tức. Mục tiêu là khiến người ta phải cầm lên xem.
    2.  **Mặt 2 (Mặt gập vào trong):** Khi người xem mở ra, mặt này phải giới thiệu ngay vấn đề một cách trực diện. Sử dụng các con số thống kê đáng báo động để tạo sự tin cậy và nhấn mạnh mức độ nghiêm trọng.
    3.  **Mặt 3 (Mặt trong, bên trái):** Bắt đầu phân tích sâu hơn về tác hại. Tập trung vào các hậu quả đối với **thể chất và tinh thần** của cá nhân người sử dụng.
    4.  **Mặt 4 (Mặt trong, trung tâm):** Mở rộng tác động ra bên ngoài. Phân tích tác hại đối với **gia đình và xã hội**. Sử dụng các câu chuyện hoặc hình ảnh ẩn dụ về sự đổ vỡ, mất mát.
    5.  **Mặt 5 (Mặt trong, bên phải):** Sau khi đã chỉ ra vấn đề và hậu quả, đây là lúc đưa ra giải pháp. Cung cấp thông điệp **hy vọng, lối thoát**, và các nguồn lực hỗ trợ cụ thể (đường dây nóng, địa chỉ tư vấn, website).
    6.  **Mặt 6 (Bìa sau):** Tổng kết lại với thông tin liên hệ rõ ràng, logo của ban ngành/tổ chức, và một **lời kêu gọi hành động (Call To Action)** mạnh mẽ, dứt khoát.

    **Yêu cầu đối với JSON Output:**
    Tạo một đối tượng JSON có key chính là `"title"` (tiêu đề chung cho tờ gấp) và `"panels"` (một mảng chứa 6 đối tượng, mỗi đối tượng đại diện cho một mặt của tờ gấp).
    Mỗi đối tượng panel phải có các key sau:
    *   `"panel_id"` (number): Từ 1 đến 6.
    *   `"panel_name"` (string): Mô tả ngắn gọn vai trò của mặt đó (ví dụ: "Bìa trước - Gây chú ý").
    *   `"title"` (string): Tiêu đề chính cho mặt đó.
    *   `"content_points"` (array of strings): Các gạch đầu dòng nội dung chính, viết bằng tiếng Việt, ngắn gọn, súc tích, dễ hiểu.
    *   `"image_brief"` (string): Một bản mô tả (brief) cực kỳ chi tiết cho AI tạo hình ảnh. Brief này phải:
        *   Mô tả rõ bối cảnh, đối tượng, cảm xúc, màu sắc chủ đạo (dựa trên Style Guide).
        *   Nhấn mạnh thông điệp ẩn dụ cần truyền tải.
        *   **CỰC KỲ QUAN TRỌNG:** Nếu cần có văn bản trong hình ảnh, hãy ghi rõ nội dung tiếng Việt cần hiển thị. Ví dụ: "Tạo hình ảnh một bàn tay đang vươn tới ánh sáng, với dòng chữ 'Luôn Có Lối Thoát' được lồng ghép một cách nghệ thuật".

    **QUAN TRỌNG:** Chỉ trả về một đối tượng JSON hợp lệ, không có bất kỳ văn bản giải thích nào khác.
    """
    return prompt
