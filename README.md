# Sổ Tay Tác Chiến Nâng Cấp - Lifetouch AI

**Phiên bản:** 3.0 (Crisis Response Edition)

## Tổng Quan

Đây là phiên bản nâng cấp của bộ công cụ tác chiến, được tối ưu hóa đặc biệt để xử lý các đề bài phức tạp, nhạy cảm và đòi hỏi chiều sâu về nội dung như đề tài "Tuyên truyền phòng chống chất kích thích".

Kiến trúc cốt lõi vẫn giữ nguyên sự module hóa, nhưng bộ não (Thư viện Prompt) và các cơ chế an toàn (Quản lý chi phí) đã được nâng cấp đáng kể.

## Các Nâng Cấp Chính

1.  **Thư Viện Prompt Chuyên Sâu (`lib/prompts.py`):**
    *   **Prompt Tạo Style Guide:** Không còn chung chung, prompt mới yêu cầu AI đóng vai một Chuyên gia Truyền thông Y tế Cộng đồng, tạo ra một Style Guide với `tone_of_voice` (giọng văn) đồng cảm, không phán xét và các ràng buộc pháp lý, giáo dục (`legal_and_educational_constraints`).
    *   **Prompt Tạo Cấu Trúc Nội Dung:** Sử dụng Chain-of-Thought phức tạp hơn, phân tích sâu đối tượng và mục tiêu truyền thông. Cấu trúc JSON đầu ra được làm giàu với các `content_elements` có `type` rõ ràng (ví dụ: `infographic_item`, `personal_story`, `hotline`) để định hướng AI tốt hơn.

2.  **Quản Lý Chi Phí Cảnh Báo Sớm (`lib/api_client.py` & `config.py`):**
    *   Thêm cơ chế cảnh báo khi chi phí sử dụng vượt ngưỡng 50% ngân sách (`BUDGET_WARNING_THRESHOLD`), giúp đội thi chủ động điều chỉnh chiến lược, tránh cạn kiệt tài nguyên.

3.  **Cấu Trúc Dự Án:**
    *   Vẫn giữ nguyên cấu trúc module hóa dễ hiểu và dễ bảo trì.

## Hướng Dẫn Vận Hành

Thực hiện theo các bước sau để tạo ra bộ sản phẩm hoàn chỉnh.

### Bước 1: Cài Đặt Môi Trường

1.  **Tạo file `.env`:**
    Sao chép file `.env.example` thành một file mới tên là `.env`.

    ```bash
    cp .env.example .env
    ```

2.  **Điền API Key:**
    Mở file `.env` và điền API Key do Ban tổ chức cung cấp.

    ```
    API_KEY="YOUR_API_KEY_HERE"
    ```

3.  **Cài Đặt Thư Viện:**
    Chạy lệnh sau để cài đặt các thư viện Python cần thiết.

    ```bash
    pip install -r requirements.txt
    ```

### Bước 2: Thực Thi Master Workflow

Sử dụng script `main.py` để thực thi toàn bộ pipeline. Cung cấp chủ đề của đề bài thông qua cờ `--topic`.

**Ví dụ lệnh chạy:**

```bash
python main.py --topic "Tờ gấp tuyên truyền nâng cao nhận thức về tác hại của chất kích thích (ma tuý, rượu bia) cho cộng đồng tại các điểm công cộng."
```

### Bước 3: Kiểm Tra Kết Quả

Sau khi script chạy xong, toàn bộ kết quả sẽ nằm trong thư mục `generated_outputs/`:

*   `style_guide.json`: "Hạt giống" phong cách, định hình toàn bộ cảm xúc và hình ảnh của sản phẩm.
*   `flyer_blueprint.json`: "Linh hồn" của tờ gấp, chứa toàn bộ cấu trúc, nội dung văn bản và ý tưởng hình ảnh cho 6 mặt.
*   `assets/`: Thư mục chứa tất cả các file hình ảnh (`.png`) đã được AI tạo ra dựa trên `flyer_blueprint.json` và `style_guide.json`.

### Bước 4: Dàn Trang và Hoàn Thiện

Sử dụng các file đã tạo ở Bước 3 và một công cụ thiết kế đồ họa (Adobe Illustrator, InDesign, Canva) để dàn trang, sắp xếp nội dung và hình ảnh theo đúng bố cục của tờ gấp A4 gấp ba và xuất ra file PDF/JPG cuối cùng để nộp bài.