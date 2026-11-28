# Kết nối model thật

Windows: terminal 1 chạy `powershell -File scripts/start-model.ps1`.
Script tải llama.cpp b12823 CPU và GGUF Qwen từ publisher Qwen, kiểm SHA-256.
Terminal 2 chép `.env.example` sang `.env` nếu chưa có rồi chạy `python run.py eval --try`.
Model/API bind 127.0.0.1:8765, không mở ra mạng LAN; tắt terminal server để dừng.

Model source: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
Server source: https://github.com/ggml-org/llama.cpp/releases/tag/b12823
Docs: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
Xem 28/11/2026. Tên model trong mọi lượt thật: Qwen2.5-0.5B-Instruct-Q4_K_M.

Không đặt API key vào source. Code hỗ trợ endpoint chat/completions tương thích OpenAI qua
MODEL_BASE_URL, MODEL_NAME, API_KEY trong .env; chưa kiểm hosted model, không claim chạy cloud.
Nếu chuyển model/cấu hình, chạy eval và simulate thành lượt mới; không dùng rate model cũ.
Không chọn MODEL_PROVIDER=fake cho kết quả nộp. Token phải có từ usage, không tự tính gần đúng.
