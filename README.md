# Demo Streamlit riêng tư

Ứng dụng thử với dữ liệu giả sinh tại chỗ để kiểm tra URL, bộ lọc và quyền người xem.

## Chạy thử cục bộ

```sh
python -m pip install -r requirements.txt
streamlit run app.py
```

## Đưa lên Community Cloud

1. Tạo repo private trong tài khoản GitHub dành riêng cho demo và commit các tệp trong thư mục này. Giữ cả thư mục `.streamlit`.
2. Trong Community Cloud, chọn repo đó, nhánh mặc định, tệp `app.py` và Python 3.12.
3. Kiểm tra app đang đặt Private trước khi gửi URL. Chỉ mời email được duyệt trong mục Share và giữ vai trò người xem.
4. Kiểm một người được mời mở được URL và một phiên chưa đăng nhập không xem được dữ liệu. Thử đổi khoảng ngày và một kênh.

Community Cloud yêu cầu GitHub OAuth scope `repo` cho repo riêng tư. Dùng tài khoản demo không có quyền vào repo công việc.
