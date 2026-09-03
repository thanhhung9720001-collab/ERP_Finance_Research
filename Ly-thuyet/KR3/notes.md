# KR3 — BUILD CORE ERP



## Action 3.1 — Chốt bài toán ABC Computer



### Mô tả ABC Mini ERP



ABC Mini ERP là một web app đơn giản mô phỏng cách một hệ thống ERP hỗ trợ hoạt động kinh doanh laptop.



Sản phẩm được xây dựng nhằm giải quyết một số vấn đề khi các bộ phận quản lý dữ liệu riêng biệt như dữ liệu bị trùng lặp, dữ liệu không đồng nhất, thông tin cập nhật chậm và các bộ phận khó phối hợp với nhau trong cùng một quy trình nghiệp vụ.



Hệ thống gồm các module chính:



- Purchasing — quản lý nghiệp vụ mua hàng.

- Inventory — quản lý nhập kho, xuất kho và tồn kho.

- Sales — quản lý nghiệp vụ bán hàng.

- Finance — quản lý các tác động tài chính như AP, AR và Payment.

- Master Data — lưu các dữ liệu dùng chung gồm Supplier, Customer và Product.



Các module sử dụng dữ liệu dùng chung và liên kết với nhau để mô phỏng cách ERP tích hợp các hoạt động trong doanh nghiệp.

---



Có, **nên note Action 3.2**, nhưng chỉ note ngắn. Đây là Action kỹ thuật nên notes cần ghi cả **mình đã làm được gì** và **mình hiểu được gì**, không cần viết dài như KR2.



Bạn có thể ghi vào `notes.md` của KR3 như sau:



```markdown

## Action 3.2 — Khởi tạo project



### Tôi đã làm được



- Tạo cấu trúc thư mục project `abc-mini-erp`.

- Tạo Python virtual environment `.venv`.

- Kích hoạt `.venv`.

- Cài các thư viện:

&#x20; - FastAPI.

&#x20; - Uvicorn.

&#x20; - SQLAlchemy.

&#x20; - psycopg2-binary.

&#x20; - python-dotenv.

- Lưu dependencies vào `requirements.txt`.

- Tạo FastAPI app trong `app/main.py`.

- Tạo endpoint `GET /health`.

- Chạy server bằng Uvicorn.

- Kiểm tra `/health` trả về `200 OK`.



### Tôi đã hiểu được



- `.venv` dùng để tạo môi trường Python riêng cho project, giúp các thư viện của project không bị trộn với môi trường Python chung của máy.



- `requirements.txt` dùng để lưu danh sách các thư viện và phiên bản mà project đang sử dụng.



- `FastAPI` được dùng để tạo backend/API cho ABC Mini ERP.



- `app = FastAPI(...)` tạo ứng dụng FastAPI chính.



- `@app.get("/health")` khai báo một endpoint sử dụng HTTP GET tại đường dẫn `/health`.



- Khi truy cập `/health`, FastAPI gọi hàm `health_check()` và trả kết quả về dưới dạng JSON.



- `Uvicorn` là server dùng để chạy ứng dụng FastAPI.



### Luồng tôi hiểu



```text

Client / Browser

&#x20;     ↓

GET /health

&#x20;     ↓

FastAPI

&#x20;     ↓

health_check()

&#x20;     ↓

JSON Response

&#x20;     ↓

200 OK

```



### Output



- [x] Cấu trúc project.

- [x] Virtual environment.

- [x] `requirements.txt`.

- [x] FastAPI app.

- [x] Endpoint `/health`.

- [x] FastAPI chạy thành công bằng Uvicorn.



### Trạng thái Action 3.2



**Đang hoàn thành một phần.**



Phần còn lại:



- Tạo PostgreSQL database.

- Cấu hình kết nối trong `.env`.

- Kết nối FastAPI với PostgreSQL.

```



Điểm cuối rất quan trọng: **Action 3.2 chưa hoàn thành hẳn** vì roadmap của chúng ta yêu cầu cả FastAPI **và PostgreSQL connection**. Hiện bạn mới xong phần FastAPI. Sau khi kết nối database thành công, ta mới đổi trạng thái thành `Đạt`.
---



## Action 3.2 — Khởi tạo project



### 1. Tôi đã làm được



- Tạo cấu trúc project `abc-mini-erp`.

- Tạo và kích hoạt môi trường ảo `.venv`.

- Cài các thư viện cần thiết:

&#x20; - FastAPI

&#x20; - Uvicorn

&#x20; - SQLAlchemy

&#x20; - psycopg2-binary

&#x20; - python-dotenv

- Lưu danh sách thư viện vào `requirements.txt`.

- Tạo FastAPI app trong `app/main.py`.

- Tạo endpoint `GET /health`.

- Chạy API bằng Uvicorn và kiểm tra `/health` trả về `200 OK`.

- Tạo database PostgreSQL `abc_mini_erp`.

- Lưu cấu hình database trong file `.env`.

- Tạo file `database/connection.py`.

- Dùng SQLAlchemy Engine để kết nối Python với PostgreSQL.

- Kiểm tra kết nối bằng câu lệnh `SELECT 1`.

- PostgreSQL trả về `1`, xác nhận kết nối thành công.



### 2. Tôi đã hiểu được



- `.venv` dùng để tách môi trường và thư viện riêng cho project.

- `requirements.txt` lưu các thư viện và phiên bản project đang sử dụng.

- `.env` dùng để lưu các cấu hình nhạy cảm như thông tin kết nối database và không nên commit lên GitHub.

- FastAPI là framework dùng để xây dựng backend/API.

- `@app.get("/health")` khai báo một API endpoint sử dụng phương thức GET.

- Uvicorn là server dùng để chạy ứng dụng FastAPI.

- SQLAlchemy Engine không phải database mà là đối tượng quản lý kết nối từ Python tới database.

- `psycopg2` là driver giúp SQLAlchemy giao tiếp với PostgreSQL.

- `SELECT 1` là một cách đơn giản để kiểm tra kết nối database có hoạt động hay không.



### 3. Luồng hiện tại



Python / FastAPI  

↓  

SQLAlchemy Engine  

↓  

psycopg2  

↓  

PostgreSQL  

↓  

Database `abc_mini_erp`



### 4. Kết quả kiểm tra



- FastAPI chạy thành công.

- Endpoint `/health` hoạt động.

- PostgreSQL kết nối thành công.

- `SELECT 1` trả về `1`.



### 5. Trạng thái



**Action 3.2 — Hoàn thành.**
---


## Action 3.3 — Master Data

### 1. Tôi đã làm được

- Thiết kế Master Data trên file Excel `ABC_Mini_ERP_Database_Design.xlsx`.
- Tạo sheet `Master_Data`.
- Thiết kế 3 bảng:
  - `suppliers`
  - `customers`
  - `products`
- Viết file `01_create_master_data_tables.sql`.
- Tạo thành công 3 bảng trong PostgreSQL.
- Viết file `02_insert_sample_master_data.sql`.
- Thêm dữ liệu mẫu cho Supplier, Customer, Product.
- Kết nối FastAPI với PostgreSQL để đọc dữ liệu.
- Xây dựng các endpoint GET:
  - `GET /suppliers`
  - `GET /customers`
  - `GET /products`
- Xây dựng Pydantic schema:
  - `SupplierCreate`
  - `CustomerCreate`
  - `ProductCreate`
- Xây dựng các endpoint POST:
  - `POST /suppliers`
  - `POST /customers`
  - `POST /products`
- Xây dựng các endpoint tìm kiếm:
  - `GET /suppliers/search`
  - `GET /customers/search`
  - `GET /products/search`
- Test các endpoint thành công với `200 OK`.

### 2. Tôi đã hiểu được

- Master Data là dữ liệu nền được nhiều module cùng sử dụng.
- Supplier, Customer và Product là 3 nhóm Master Data chính của hệ thống.
- Primary Key dùng để định danh duy nhất từng bản ghi.
- `NOT NULL` dùng để bắt buộc dữ liệu.
- `CHECK` dùng để ràng buộc giá trị hợp lệ.
- Pydantic schema giống như “người gác cổng” kiểm tra dữ liệu trước khi API xử lý.
- `GET` dùng để lấy dữ liệu.
- `POST` dùng để thêm dữ liệu mới.
- `engine.connect()` dùng để mở connection khi đọc dữ liệu.
- `engine.begin()` dùng khi thay đổi dữ liệu và cần transaction.
- `conn.execute()` dùng để thực thi SQL trên database.
- `dict(row._mapping)` chuyển một dòng kết quả SQLAlchemy thành dictionary Python.
- FastAPI tự chuyển list/dict Python thành JSON response.
- `ILIKE` trong PostgreSQL dùng để tìm kiếm không phân biệt hoa thường.

### 3. Luồng Master Data

Client
↓
FastAPI endpoint
↓
Pydantic kiểm tra dữ liệu
↓
SQLAlchemy Engine
↓
PostgreSQL
↓
suppliers / customers / products

### 4. Chức năng đã hoàn thành

| Master Data | View | Create | Search |
|---|---|---|---|
| Supplier | ✅ | ✅ | ✅ |
| Customer | ✅ | ✅ | ✅ |
| Product | ✅ | ✅ | ✅ |

### 5. Output

- Master Data đã được thiết kế trên Excel.
- Database thật đã có 3 bảng Master Data.
- Có dữ liệu mẫu để test.
- Backend có thể xem, thêm và tìm kiếm dữ liệu.
- Master Data đã sẵn sàng để được các module Purchasing, Inventory, Sales và Finance sử dụng.

### 6. Trạng thái

**Action 3.3 — Hoàn thành.**
---

## Action 3.4 — Purchasing / Purchase Order

### 1. Tôi đã làm được

- Xác định nghiệp vụ cơ bản của Purchase Order.
- Xác định Purchase Order cần tách thành 2 bảng:
  - `purchase_orders`
  - `purchase_order_items`
- Xác định quan hệ:
  - `suppliers` 1 — N `purchase_orders`
  - `purchase_orders` 1 — N `purchase_order_items`
  - `products` 1 — N `purchase_order_items`
- Vẽ ERD phần Purchasing trên draw.io.
- Thiết kế 2 bảng Purchasing trong file Excel database design.
- Viết file `02_create_purchasing_tables.sql`.
- Tạo thành công các bảng Purchasing trong PostgreSQL.
- Kiểm tra Foreign Key giữa các bảng.
- Thêm dữ liệu mẫu cho Purchase Order và Purchase Order Item.
- Xây dựng endpoint:
  - `GET /purchase-orders`
  - `GET /purchase-orders/{purchase_order_id}`
  - `POST /purchase-orders`
  - `POST /purchase-orders/{purchase_order_id}/items`
  - `PUT /purchase-orders/{purchase_order_id}/status`
- Tạo Pydantic schema:
  - `PurchaseOrderCreate`
  - `PurchaseOrderItemCreate`
  - `PurchaseOrderStatusUpdate`
- Xây dựng rule trạng thái:
  - `DRAFT → CONFIRMED`
  - `CONFIRMED → RECEIVED`
  - `DRAFT → CANCELLED`
  - `CONFIRMED → CANCELLED`
- Không cho phép:
  - `DRAFT → RECEIVED`
  - thay đổi trạng thái sau `RECEIVED`
  - thay đổi trạng thái sau `CANCELLED`
- Thêm UNIQUE constraint:
  - `UNIQUE (purchase_order_id, product_id)`
- Đảm bảo trong cùng một PO, mỗi product chỉ xuất hiện một lần.
- Xử lý trường hợp thêm product trùng trong cùng PO bằng `IntegrityError`.
- Test các endpoint và rule thành công.

### 2. Tôi đã hiểu được

- Purchase Order là đơn mua hàng từ nhà cung cấp.
- Thông tin chung của đơn mua nằm ở `purchase_orders`.
- Thông tin từng sản phẩm trong đơn nằm ở `purchase_order_items`.
- `supplier_id` trong `purchase_orders` là Foreign Key tới `suppliers`.
- `purchase_order_id` trong `purchase_order_items` cho biết item thuộc PO nào.
- `product_id` trong `purchase_order_items` cho biết item là sản phẩm nào.
- Một PO có thể có nhiều item.
- Một product có thể xuất hiện trong nhiều PO khác nhau.
- `quantity` và `purchase_price` phải lớn hơn 0.
- Giá nhập thực tế được lưu tại từng dòng `purchase_order_items`.
- Tổng tiền PO có thể tính từ:
  `SUM(quantity × purchase_price)`.
- `JOIN` được dùng để ghép dữ liệu giữa Purchase Order, Supplier, Product và Item.
- Path parameter như `{purchase_order_id}` dùng để lấy ID trực tiếp từ URL.
- `result.scalar()` dùng để lấy một giá trị đơn từ kết quả SQLAlchemy.
- `engine.begin()` phù hợp khi INSERT/UPDATE vì có transaction và commit.
- UNIQUE constraint giúp database bảo vệ rule nghiệp vụ.
- `IntegrityError` có thể được bắt để trả thông báo dễ hiểu thay vì lỗi 500.

### 3. ERD Purchasing

suppliers  
1  
↓  
N  
purchase_orders  
1  
↓  
N  
purchase_order_items  
N  
↑  
1  
products

### 4. Cấu trúc bảng

#### purchase_orders
- purchase_order_id
- supplier_id
- order_date
- status

#### purchase_order_items
- purchase_order_item_id
- purchase_order_id
- product_id
- quantity
- purchase_price

### 5. Luồng nghiệp vụ hiện tại

Chọn Supplier  
↓  
Tạo Purchase Order  
↓  
Trạng thái `DRAFT`  
↓  
Thêm Product vào PO  
↓  
Nhập quantity và purchase_price  
↓  
Xác nhận PO  
↓  
`CONFIRMED`  
↓  
Chờ bước nhận hàng ở Inventory

### 6. Rule V1

- Mỗi PO thuộc một Supplier.
- Một PO có nhiều Product.
- Mỗi Product chỉ xuất hiện một lần trong cùng một PO.
- Nếu mua thêm cùng Product thì phải tăng quantity thay vì tạo dòng trùng.
- `quantity > 0`.
- `purchase_price > 0`.
- PO phải được `CONFIRMED` trước khi có thể chuyển sang `RECEIVED`.

### 7. Output

- ERD Purchasing đã được thiết kế.
- Excel Database Design đã có cấu trúc Purchasing.
- PostgreSQL đã có các bảng Purchasing và quan hệ PK/FK.
- Backend có thể:
  - xem danh sách PO
  - xem chi tiết PO
  - tạo PO
  - thêm item
  - cập nhật trạng thái
- Các rule nghiệp vụ cơ bản đã được kiểm tra.

### 8. Trạng thái

**Action 3.4 — Hoàn thành.**