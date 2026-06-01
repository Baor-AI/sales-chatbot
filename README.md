# 🛍️ TechStyle Sales Chatbot

Chatbot tư vấn bán hàng tự động sử dụng **Claude AI**, xây dựng bằng **Python + FastAPI**.

## 🚀 Tính năng
- Tư vấn sản phẩm thông minh bằng tiếng Việt
- Giao diện chat đẹp, chạy trên trình duyệt
- Nhớ lịch sử hội thoại trong phiên
- Dễ dàng thêm/sửa sản phẩm qua file JSON

## 🛠️ Cài đặt (Windows + VSCode)

### Bước 1: Cài Python
Tải tại https://python.org (chọn Python 3.10+, tick "Add to PATH")

### Bước 2: Mở project trong VSCode
```
File → Open Folder → chọn thư mục sales-chatbot
```

### Bước 3: Mở Terminal trong VSCode
```
Terminal → New Terminal
```

### Bước 4: Cài thư viện
```bash
pip install -r requirements.txt
```

### Bước 5: Đặt API Key
```bash
# Windows (Command Prompt)
set ANTHROPIC_API_KEY=sk-ant-xxxxxxxx

# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="sk-ant-xxxxxxxx"
```

### Bước 6: Chạy server
```bash
python main.py
```

### Bước 7: Mở trình duyệt
Truy cập: **http://localhost:8000**

## 📦 Thêm sản phẩm
Chỉnh sửa file `products.json`, thêm sản phẩm theo định dạng:
```json
{
  "name": "Tên sản phẩm",
  "price": 299000,
  "description": "Mô tả ngắn"
}
```

## 🏗️ Kiến trúc
```
index.html  →  FastAPI (main.py)  →  Claude API
                    ↓
              products.json (dữ liệu sản phẩm)
```

## 📝 Tech Stack
- **Backend**: Python, FastAPI, Uvicorn
- **AI**: Anthropic Claude API
- **Frontend**: HTML, CSS, JavaScript (Vanilla)
