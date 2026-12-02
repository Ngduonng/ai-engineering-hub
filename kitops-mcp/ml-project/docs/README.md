# 🤖 Demo Huấn luyện Mô hình Tối giản

Một ví dụ tinh gọn minh họa cách huấn luyện một mô hình Machine Learning đơn giản bằng Python, scikit-learn và pandas.

## 📋 Mục lục

- [Cài đặt](#️-cài-đặt)
- [Chạy các Script](#-chạy-các-script)
- [Cấu trúc dự án](#-cấu-trúc-dự-án)
- [Sử dụng mô hình đã huấn luyện](#-sử-dụng-mô-hình-đã-huấn-luyện)
- [Khắc phục sự cố](#-khắc-phục-sự-cố)
- [Các bước tiếp theo](#-các-bước-tiếp-theo)

## ⚙️ Cài đặt

Đầu tiên, hãy đảm bảo bạn đã cài đặt Python 3.11+ trên hệ thống. Cài đặt các thư viện phụ thuộc cần thiết:

```bash
# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**requirements.txt**:

```
pandas
scikit-learn
```

## 🚀 Chạy các Script

### Huấn luyện mô hình

Huấn luyện mô hình hồi quy logistic (logistic regression) bằng cách chạy:

```bash
python train.py
```

Script này thực hiện các thao tác sau:

- Tải dữ liệu từ `data/sample.csv`
- Tiền xử lý các đặc trưng (features) và biến mục tiêu (target variables)
- Huấn luyện mô hình hồi quy logistic trên dữ liệu
- Lưu mô hình đã huấn luyện dưới dạng `model.pkl` trong thư mục `model`

## 📁 Cấu trúc dự án

```
ml-project/
├── data/
│   └── sample.csv
├── train.py
├── requirements.txt
├── model/
│   └── model.pkl (generated after training)
└── docs/
    ├── README.md
    └── LICENSE
```

## 🔍 Sử dụng mô hình đã huấn luyện

Sau khi huấn luyện, bạn có thể sử dụng mô hình trong các ứng dụng của mình:

```python
import pickle
import pandas as pd

# Load the trained model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

# Prepare your data (ensure it has the same format as training data)
new_data = pd.read_csv('path/to/new_data.csv')

# Make predictions
predictions = model.predict(new_data)
print(predictions)
```

## ❓ Khắc phục sự cố

- **Thiếu thư viện phụ thuộc**: Đảm bảo tất cả các gói đã được cài đặt qua `pip install -r requirements.txt`
- **Lỗi không tìm thấy tệp**: Kiểm tra xem tệp dữ liệu của bạn có tồn tại trong thư mục `data/` hay không
- **Xung đột phiên bản**: Xác minh phiên bản Python của bạn là 3.11+ và phiên bản các gói khớp với yêu cầu
- **Vấn đề bộ nhớ**: Đối với các dataset lớn, hãy cân nhắc xử lý theo lô (batch processing) hoặc tăng tài nguyên hệ thống

## 🔮 Các bước tiếp theo

- Thêm kiểm chứng chéo (cross-validation) để cải thiện độ ổn định của mô hình
- Thử nghiệm với các thuật toán ML khác ngoài hồi quy logistic
- Triển khai tinh chỉnh siêu tham số (hyperparameter tuning) để tối ưu hóa hiệu suất mô hình
- Thêm trực quan hóa dữ liệu để hiểu rõ hơn về dataset của bạn
