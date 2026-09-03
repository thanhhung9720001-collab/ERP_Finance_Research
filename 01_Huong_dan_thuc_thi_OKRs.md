# HƯỚNG DẪN THỰC THI OKRs — ABC MINI ERP

## 1. MỤC ĐÍCH CỦA FILE

File này dùng để hướng dẫn cách thực thi roadmap:

> **Xây dựng ABC Mini ERP và học ERP Finance thông qua thực hành.**

File `00_Roadmap_ERP_Finance.md` trả lời:

- Tôi đang xây sản phẩm gì?
- Objective là gì?
- Các KR cần đạt là gì?
- Các Action chính là gì?
- Definition of Done của project là gì?

File hướng dẫn thực thi này trả lời:

- Mỗi buổi nên bắt đầu từ đâu?
- Nên build gì trước?
- Khi nào cần học thêm kiến thức?
- Khi gặp thuật ngữ mới phải xử lý thế nào?
- Khi code bị lỗi thì xử lý thế nào?
- Khi nào một Action được xem là hoàn thành?
- Cách kiểm tra mức hiểu.
- Cách ghi notes.
- Cách cập nhật checkpoint.
- Cách tránh project bị mở rộng quá mức.

---

# 2. TƯ DUY THỰC THI MỚI

Không còn học theo kiểu:

```text
Học lý thuyết
      ↓
Học thêm thuật ngữ
      ↓
Ghi notes
      ↓
Cố nhớ
      ↓
Sau này mới tìm cách áp dụng
```

Từ KR3 trở đi, thực hiện theo hướng:

```text
Bài toán thực tế
      ↓
Feature cần xây
      ↓
Tự phân tích
      ↓
Bắt đầu Build
      ↓
Gặp kiến thức còn thiếu
      ↓
Learn When Needed
      ↓
Quay lại Build
      ↓
Run / Test
      ↓
Explain
      ↓
Verify
      ↓
Checkpoint
```

Nguyên tắc:

> **Build là trung tâm. Kiến thức được học để phục vụ việc Build.**

Không học một khái niệm chỉ vì nó xuất hiện trong tài liệu ERP.

---

# 3. NGUYÊN TẮC THỰC THI

## Nguyên tắc 1 — Objective và KR quyết định hướng đi

Không thay đổi Objective chỉ vì một buổi làm chậm.

KR xác định kết quả cần đạt.

Action xác định việc cần làm.

---

## Nguyên tắc 2 — Action quyết định kiến thức cần học

Không để:

- course;
- video;
- website;
- vendor;
- tutorial;

quyết định roadmap.

Luồng đúng:

```text
KR
↓
Action
↓
Feature
↓
Câu hỏi phát sinh
↓
Nguồn cần dùng
```

---

## Nguyên tắc 3 — Làm tới đâu, học tới đó

Ví dụ đang xây:

```text
Purchase Order
```

Nếu chưa hiểu:

> Tại sao cần `purchase_order_items`?

thì mới học:

- một Purchase Order có nhiều dòng hàng;
- quan hệ 1-N;
- PO Header và PO Item.

Không mở rộng sang:

- Purchase Requisition;
- Approval Workflow;
- Tender;
- Procurement Planning;

nếu Action hiện tại chưa cần.

---

## Nguyên tắc 4 — Không đánh giá tiến độ bằng thời gian học

Không đánh giá bằng:

> Hôm nay tôi học ERP 3 tiếng.

Hoặc:

> Tôi xem 4 video.

Hoặc:

> Tôi đọc 30 trang documentation.

Đánh giá bằng:

> Feature nào đã chạy?

> Tôi hiểu được gì?

> Tôi giải thích được gì?

---

## Nguyên tắc 5 — Output bắt buộc phải nhìn thấy được

Từ KR3 trở đi, mỗi Action phải có ít nhất một output như:

- Database table.
- API endpoint.
- UI.
- Feature chạy được.
- Test case.
- Data thực tế.
- Diagram.
- Business case.
- Giải thích bằng lời của mình.

Action không có output cụ thể thì khó đánh giá là đã hoàn thành hay chưa.

---

## Nguyên tắc 6 — Không copy code mà không hiểu

Code có thể:

- tự viết;
- được ChatGPT hướng dẫn;
- tham khảo documentation;
- tham khảo ví dụ.

Nhưng sau khi chạy được phải trả lời:

1. Input là gì?
2. Đoạn code xử lý gì?
3. Output là gì?
4. Database thay đổi gì?
5. Vì sao cần đoạn code này?
6. Nếu bỏ đoạn này thì chuyện gì xảy ra?

Nếu không giải thích được:

> Action chưa hoàn thành về mặt học.

---

## Nguyên tắc 7 — CORE Knowledge tối thiểu 3/5

| Mức | Ý nghĩa |
|---:|---|
| 0 | Chưa biết |
| 1 | Đã nghe qua |
| 2 | Hiểu khi nhìn tài liệu/code |
| 3 | Không nhìn vẫn giải thích được |
| 4 | Tự áp dụng vào case hoặc chức năng mới |
| 5 | Có thể giải thích rõ cho người khác |

Mục tiêu:

- Kiến thức CORE: **≥ 3/5**
- Những phần tự xây trực tiếp: cố gắng **4/5**

Không cần mọi kiến thức ERP đạt 5/5.

---

## Nguyên tắc 8 — Không mở rộng project vô hạn

Ưu tiên:

```text
Business Flow đúng
        ↓
Database đúng
        ↓
Backend chạy
        ↓
Integration chạy
        ↓
Demo được
```

Sau đó mới nghĩ tới:

- UI đẹp.
- Animation.
- Login phức tạp.
- Multiple roles.
- Notification.
- Approval nhiều cấp.
- Advanced report.

---

# 4. QUY TRÌNH TRƯỚC MỖI BUỔI LÀM

Trước khi bắt đầu:

## Bước 1 — Mở Roadmap

Mở:

```text
00_Roadmap_ERP_Finance.md
```

Xác định:

- KR hiện tại.
- Action hiện tại.
- Feature cần hoàn thành.

---

## Bước 2 — Mở Checkpoint gần nhất

Xem:

- Action đã hoàn thành.
- Feature đã chạy.
- Bug còn lại.
- Kiến thức chưa chắc.
- Việc đầu tiên của buổi tiếp theo.

---

## Bước 3 — Xác định trạng thái project

Tự trả lời:

```text
Project hiện đang chạy tới đâu?
```

Ví dụ:

```text
Supplier: Done
Customer: Done
Product: Done
Purchase Order: đang làm
Goods Receipt: chưa làm
```

---

## Bước 4 — Chọn một mục tiêu thắng

Mỗi buổi chỉ nên có **một mục tiêu thắng chính**.

Ví dụ:

> Hôm nay Create Purchase Order phải chạy được end-to-end.

Hoặc:

> Hôm nay Receive Goods phải cập nhật Inventory đúng.

Không đặt mục tiêu:

> Học Purchasing.

Vì quá rộng và khó kiểm chứng.

---

## Bước 5 — Xác định thời gian thực tế

Ví dụ:

```text
60 phút
90 phút
2 giờ
3 giờ
```

Thời gian chỉ dùng để:

- giới hạn scope;
- chọn số Action phù hợp.

Không dùng làm deadline ép học.

---

# 5. PROMPT BẮT ĐẦU MỘT BUỔI LÀM

Có thể gửi ChatGPT:

> Hôm nay tôi tiếp tục ABC Mini ERP.
>
> KR hiện tại:
>
> ...
>
> Action hiện tại:
>
> ...
>
> Trạng thái project:
>
> ...
>
> Checkpoint gần nhất:
>
> ...
>
> Thời gian tôi có:
>
> ...
>
> Hãy cùng tôi xây Execution Guide cho buổi này.
>
> Ưu tiên Build.
>
> Chỉ bổ sung kiến thức khi feature hiện tại thực sự cần.
>
> Không mở rộng sang topic ngoài Action.

---

# 6. WORKFLOW CHUẨN TRONG MỘT BUỔI

Workflow:

```text
Recall
  ↓
Define
  ↓
Build
  ↓
Learn When Needed
  ↓
Continue Build
  ↓
Run
  ↓
Test
  ↓
Explain
  ↓
Verify
  ↓
Checkpoint
```

---

# 7. RECALL — GỢI LẠI TRƯỚC KHI LÀM

Trước khi tiếp tục Action:

- Không mở notes ngay.
- Không hỏi ChatGPT đáp án ngay.
- Không xem code cũ quá lâu.

Tự nói:

- Hôm trước mình đã làm gì?
- Feature đang chạy thế nào?
- Bảng nào đã có?
- API nào đã có?
- Business Flow đang tới đâu?
- Điều gì mình còn nhớ về nghiệp vụ này?

Ví dụ:

> Purchase Order dùng để ghi nhận việc doanh nghiệp đặt mua hàng từ Supplier.

Không cần recall toàn bộ ERP mỗi ngày.

Chỉ recall:

> phần liên quan trực tiếp tới Action hiện tại.

---

# 8. DEFINE — XÁC ĐỊNH FEATURE TRƯỚC KHI CODE

Trước khi viết code, trả lời:

## 8.1. Business Question

Người dùng đang muốn làm gì?

Ví dụ:

> Người phụ trách Purchasing muốn tạo một Purchase Order để đặt mua laptop từ Supplier.

---

## 8.2. Input

Cần dữ liệu gì?

Ví dụ:

```text
Supplier
Product
Quantity
Unit Price
Order Date
```

---

## 8.3. Process

Hệ thống phải xử lý gì?

Ví dụ:

```text
Nhận Supplier
↓
Nhận Product
↓
Nhận Quantity
↓
Tính Line Total
↓
Tính Total Amount
↓
Lưu Purchase Order
```

---

## 8.4. Output

Người dùng nhận được gì?

Ví dụ:

```text
PO-00001
Supplier: ASUS
Total: 300,000,000
Status: Draft
```

---

## 8.5. Database

Table nào liên quan?

Ví dụ:

```text
suppliers
products
purchase_orders
purchase_order_items
```

---

## 8.6. Integration

Module khác có bị ảnh hưởng chưa?

Ví dụ với Purchase Order:

```text
Purchasing: Có
Inventory: Chưa
Finance: Chưa hoặc chưa ghi nhận theo rule V1
```

---

# 9. BUILD — BẮT ĐẦU THỰC HÀNH

Sau khi hiểu yêu cầu:

→ bắt đầu xây.

Không cần học hết lý thuyết trước.

Có thể đi theo:

```text
Database
↓
Model
↓
Schema
↓
Service / Logic
↓
API
↓
Test
↓
UI
```

Thứ tự có thể thay đổi tùy feature.

---

# 10. LEARN WHEN NEEDED — HỌC KHI THỰC SỰ CẦN

Trong lúc Build nếu gặp:

> Tôi không hiểu cái này.

dừng tại đúng điểm đó.

Ví dụ:

> Tại sao Purchase Order cần bảng Item riêng?

Lúc này mới học:

- Header.
- Line Item.
- Quan hệ 1-N.

Không học toàn bộ Purchasing module.

---

## Quy trình Learn When Needed

```text
Gặp lỗ hổng
↓
Viết câu hỏi cụ thể
↓
Tìm nguồn ngắn nhất
↓
Hiểu
↓
Đóng nguồn
↓
Tự giải thích
↓
Quay lại Build
```

---

# 11. SỬ DỤNG NGUỒN

## Nguồn dùng để

- Kiểm chứng thuật ngữ.
- Hiểu nghiệp vụ.
- Kiểm tra workflow.
- Kiểm tra điểm chưa chắc.
- Tìm syntax kỹ thuật.

---

## Không dùng nguồn để

- Học toàn bộ ERP.
- Học hết Odoo.
- Học hết SAP.
- Học hết Microsoft Dynamics.
- Xem tutorial dài chỉ vì đã bắt đầu.

---

## Nguồn ưu tiên

Khi học ERP nghiệp vụ:

- Microsoft Learn.
- Odoo Documentation.
- Vendor ERP documentation.

Khi học code:

- FastAPI Documentation.
- SQLAlchemy Documentation.
- PostgreSQL Documentation.
- Pydantic Documentation.
- Documentation chính thức của công nghệ đang dùng.

---

# 12. CLOSE SOURCE — ĐÓNG NGUỒN

Sau khi có đủ thông tin:

- đóng documentation;
- dừng video;
- đóng câu trả lời AI dài;
- quay lại project.

Sau đó tự nói:

> Tôi vừa học điều gì và nó giúp Feature này như thế nào?

Nếu không giải thích được:

→ chưa hiểu.

---

# 13. RUN — CHẠY FEATURE

Feature phải được chạy thật.

Không xem code compile là đủ.

Ví dụ:

```text
POST /purchase-orders
```

phải thực sự:

- nhận request;
- validate;
- lưu database;
- trả response.

---

# 14. TEST — KIỂM TRA FEATURE

Mỗi feature phải có ít nhất một Happy Path.

Ví dụ:

```text
Supplier tồn tại
Product tồn tại
Quantity = 20
Unit Price = 15,000,000
```

Expected:

```text
Purchase Order được tạo
Total = 300,000,000
```

---

## Nên có thêm Edge Case nếu phù hợp

Ví dụ:

```text
Quantity = 0
```

→ Reject.

Hoặc:

```text
Product không tồn tại
```

→ Reject.

Không cần test mọi trường hợp ngay từ V1.

---

# 15. EXPLAIN — GIẢI THÍCH SAU KHI CODE CHẠY

Đây là bước bắt buộc.

Sau khi feature chạy, đóng code hoặc không nhìn quá nhiều.

Tự trả lời:

1. Feature này giải quyết nghiệp vụ gì?
2. Module nào chịu trách nhiệm?
3. Input là gì?
4. Database table nào tham gia?
5. Data nào được tạo?
6. Data nào thay đổi?
7. Module khác bị ảnh hưởng chưa?
8. Finance bị ảnh hưởng chưa?
9. Tại sao feature này cần tồn tại?

---

# 16. VERIFY — KIỂM CHỨNG

Sau khi tự giải thích:

mới kiểm tra với:

- notes;
- documentation;
- ChatGPT;
- source đáng tin cậy.

Mục tiêu:

> kiểm tra mình hiểu đúng hay không.

Không dùng Verify để:

> mở thêm 20 thuật ngữ mới.

---

# 17. NOTES — CÁCH GHI CHÚ

Notes không phải textbook.

Không cần ghi:

> toàn bộ định nghĩa từ documentation.

Chỉ ghi:

```markdown
## Purchase Order

### Tôi hiểu

Purchase Order là ...

### Trong ABC Mini ERP

...

### Data liên quan

...

### Module liên quan

...

### Điều tôi cần nhớ

...
```

---

## Notes nên trả lời

```text
Khái niệm này là gì?
↓
Tại sao tôi cần nó?
↓
Nó xuất hiện ở đâu trong project?
```

---

# 18. OUTPUT CỦA MỖI ACTION

Mỗi Action nên có hai nhóm Output.

## Product Output

Ví dụ:

- Table.
- API.
- UI.
- Feature.
- Test.

---

## Learning Output

Ví dụ:

- Tự giải thích.
- Sơ đồ.
- Case.
- Notes.
- Mức hiểu.

Một Action chỉ có Product Output nhưng không hiểu:

→ chưa đạt mục tiêu học.

Một Action chỉ có Learning Output nhưng không có feature:

→ chưa đạt mục tiêu project.

---

# 19. STOP RULES

## Stop Rule 1 — Source quá dài

Nếu một nguồn mất khoảng 15–20 phút mà vẫn không giúp giải quyết câu hỏi hiện tại:

→ đổi nguồn.

---

## Stop Rule 2 — Tài liệu đi ngoài Action

Ví dụ đang làm Purchase Order mà tài liệu đi sang:

- Approval Workflow.
- Procurement Planning.
- Request for Quotation nâng cao.
- Tax.
- Multi-company.

Nếu Feature chưa cần:

→ dừng.

---

## Stop Rule 3 — Gặp thuật ngữ mới không liên quan

Không tạo chain:

```text
Purchase Order
↓
Purchase Requisition
↓
Procurement
↓
MRP
↓
Manufacturing
↓
BOM
```

nếu Action chỉ cần Purchase Order.

---

## Stop Rule 4 — UI đẹp trước nghiệp vụ

Nếu đang:

- chọn màu;
- chỉnh icon;
- animation;
- spacing;

nhưng backend chưa chạy:

→ dừng UI.

Quay lại Core Flow.

---

## Stop Rule 5 — Copy code

Nếu thấy mình:

> copy code rồi chạy nhưng không hiểu.

→ dừng.

Tự giải thích từng phần chính.

---

## Stop Rule 6 — Bug kéo quá lâu

Nếu bug kéo dài và không còn học được gì:

→ tách bug thành vấn đề nhỏ.

Ví dụ:

```text
API không chạy
```

chia:

```text
Request có vào không?
Database có kết nối không?
Schema có validate không?
Query có lỗi không?
```

---

## Stop Rule 7 — Action quá lớn

Nếu một Action không thể hoàn thành trong thời gian hợp lý:

→ chia nhỏ.

Ví dụ:

```text
Làm Inventory
```

quá lớn.

Chia:

```text
Create Stock Table
Receive Goods
View Stock
Delivery
Stock Movement
```

---

## Stop Rule 8 — Học lại toàn bộ vì quên một điểm

Nếu chỉ quên:

> AP khác AR.

→ sửa đúng điểm đó.

Không học lại toàn bộ KR2.

---

## Stop Rule 9 — Project vượt scope

Nếu tính năng:

- không phục vụ P2P;
- không phục vụ O2C;
- không phục vụ Finance Integration;
- không phục vụ ERD/report/demo;

→ cân nhắc để sau V1.

---

# 20. MINIMUM SESSION — KHI CHỈ CÓ 60–90 PHÚT

Không cố làm cả một module.

## 10 phút — Recall

- mở checkpoint;
- nhớ lại feature;
- xác định vấn đề.

---

## 40–60 phút — CORE Build

Chỉ chọn một output.

Ví dụ:

> Tạo được endpoint Create Supplier.

---

## 10 phút — Test + Explain

- chạy feature;
- tự giải thích.

---

## 5–10 phút — Checkpoint

Ghi:

- đã làm gì;
- hiểu gì;
- bug gì;
- việc đầu tiên tiếp theo.

---

# 21. DAILY / SESSION EXECUTION GUIDE

Mỗi buổi có thể tạo:

```text
Huong_dan_thuc_thi_DD-MM.md
```

Không bắt buộc nếu buổi rất ngắn.

---

## Cấu trúc chuẩn

```markdown
# EXECUTION GUIDE — DD/MM

## 1. Trạng thái trước buổi làm

KR:

Action:

Feature đang làm:

Feature đã hoàn thành:

Bug còn lại:

Kiến thức chưa chắc:

---

## 2. Mục tiêu thắng

...

---

## 3. Product Output bắt buộc

- ...

---

## 4. Learning Output bắt buộc

- ...

---

## 5. Build Plan

### Step 1
...

### Step 2
...

### Step 3
...

---

## 6. Kiến thức chỉ học khi cần

- ...

---

## 7. Test Case

Input:

Expected Output:

---

## 8. Câu hỏi tự giải thích

1. ...
2. ...
3. ...

---

## 9. Stop Rules

- ...

---

## 10. Checkpoint

...
```

---

# 22. CÁCH XÂY EXECUTION GUIDE

Không cố tạo toàn bộ lịch từ đầu project.

Guide của mỗi buổi dựa trên:

- KR hiện tại.
- Action hiện tại.
- Feature đang làm.
- Code thực tế.
- Bug thực tế.
- Checkpoint trước.
- Thời gian thực tế.

---

# 23. TEMPLATE CHECKPOINT SAU MỖI ACTION

```markdown
# CHECKPOINT — Action X.X

## 1. Feature đã hoàn thành

- [ ] ...

## 2. Product Output

### Database
- ...

### API
- ...

### UI
- ...

### Test
- ...

## 3. Tôi đã hiểu được

- ...
- ...
- ...

## 4. Tôi chưa hiểu hoặc chưa chắc

- ...
- ...

## 5. Bug / Technical Debt còn lại

- ...
- ...

## 6. Kiến thức cần kiểm chứng

- ...

## 7. Mức hiểu

| Nội dung | Điểm |
|---|:---:|
| ... | __/5 |

## 8. Trạng thái Action

- [ ] Đạt
- [ ] Chưa đạt
- [ ] Đạt một phần

## 9. Việc đầu tiên của buổi tiếp theo

...
```

---

# 24. CHECKPOINT SAU MỖI KR

Sau mỗi KR ghi:

```markdown
# CHECKPOINT — KRX

## 1. Actions đã hoàn thành

- [x] ...
- [x] ...

## 2. Feature đã hoàn thành

- ...

## 3. Tôi đã hiểu được

- ...

## 4. Output đã tạo

- ...

## 5. Bug / lỗ hổng còn lại

- ...

## 6. Điểm cần kiểm chứng

- ...

## 7. Mức hiểu

| Nội dung | Điểm |
|---|:---:|
| ... | __/5 |

## 8. Điều kiện KR

- [x] ...
- [x] ...

## 9. Trạng thái KR

- [ ] Đạt
- [ ] Chưa đạt

## 10. Việc tiếp theo

...
```

---

# 25. QUY TẮC SỬ DỤNG CHATGPT

ChatGPT được dùng để:

- đặt câu hỏi giúp phân tích Feature;
- giải thích thuật ngữ;
- giải thích documentation tiếng Anh;
- hướng dẫn code từng bước;
- debug;
- review database;
- review API;
- review ERD;
- review business logic;
- kiểm tra cách hiểu;
- kiểm chứng nghiệp vụ;
- tạo câu hỏi Q&A.

---

## ChatGPT không nên được dùng để

- viết toàn bộ project thay tôi;
- đưa toàn bộ code một lần khi tôi chưa hiểu cấu trúc;
- viết thay notes;
- viết thay toàn bộ báo cáo;
- mở rộng scope không cần thiết;
- đưa thêm thuật ngữ chỉ để “biết nhiều hơn”.

---

## Quy trình khi hỏi ChatGPT về code

Tốt nhất:

```text
Tôi mô tả vấn đề
↓
Tôi thử suy nghĩ
↓
ChatGPT gợi ý
↓
Tôi code
↓
Chạy
↓
Tôi giải thích
↓
ChatGPT review
```

---

# 26. QUY TẮC HỌC THUẬT NGỮ

Mỗi thuật ngữ mới ghi theo:

```text
Thuật ngữ
↓
Ý nghĩa bằng lời của tôi
↓
Feature trong ABC Mini ERP
```

Ví dụ:

```text
Goods Receipt
↓
Ghi nhận việc hàng thực tế được nhận
↓
Receive Goods
↓
Inventory tăng
```

Không học list từ vựng ERP riêng.

---

# 27. QUY TẮC VỀ DATABASE

Database phải phản ánh nghiệp vụ.

Không tạo table chỉ vì:

> ERP ngoài đời có table đó.

Mỗi table phải trả lời:

> Nó đang lưu Business Entity hoặc Business Event nào?

---

## Khi tạo table phải hiểu

- Primary Key.
- Foreign Key.
- Quan hệ.
- Cardinality.
- Dữ liệu nào dùng chung.
- Module nào dùng table này.

---

# 28. QUY TẮC VỀ API

Mỗi API phải gắn với một Business Action.

Ví dụ:

```text
POST /purchase-orders
```

tương ứng:

> Người dùng tạo Purchase Order.

Không tạo endpoint chỉ để cho đủ CRUD nếu nghiệp vụ chưa cần.

---

# 29. QUY TẮC VỀ UI

UI V1 ưu tiên:

- dễ hiểu;
- thao tác được;
- demo được.

Không ưu tiên:

- đẹp tuyệt đối;
- nhiều hiệu ứng;
- responsive hoàn hảo.

UI chỉ cần giúp nhìn thấy:

```text
Business Action
↓
System Result
```

---

# 30. QUY TẮC VỀ BUSINESS RULE

Mỗi rule của ABC Mini ERP cần phân biệt:

```text
Rule của Prototype
```

và:

```text
Quy tắc chung của mọi ERP
```

Không được tự suy diễn:

> App của tôi làm như vậy nên mọi ERP đều làm như vậy.

Ví dụ:

> Khi nào Vendor Invoice tạo AP?

Nếu project chọn rule cụ thể:

→ ghi rõ đây là rule của V1.

Nếu cần xác minh nghiệp vụ thực tế:

→ kiểm tra nguồn độc lập.

---

# 31. QUY TẮC VERIFY NGHIỆP VỤ

Khi gặp vấn đề kế toán/ERP nhạy cảm:

- AP recognition.
- AR recognition.
- Payment.
- Journal Entry.
- Inventory accounting.
- Asset Accounting.
- GL.

Không tự đoán.

Quy trình:

```text
Tự hiểu
↓
Build Rule dự kiến
↓
Kiểm chứng nguồn
↓
Sửa nếu cần
↓
Ghi rõ Rule V1
```

---

# 32. QUY TẮC TEST END-TO-END

Không chỉ test từng API riêng.

Cuối KR3 phải chạy một case:

```text
Supplier
↓
Product
↓
Purchase Order
↓
Goods Receipt
↓
Inventory
↓
Vendor Invoice
↓
AP
↓
Vendor Payment
↓
Customer
↓
Sales Order
↓
Delivery
↓
Inventory
↓
Customer Invoice
↓
AR
↓
Customer Payment
```

Nếu một đoạn không chạy:

→ Integration chưa hoàn thành.

---

# 33. CÂU HỎI KIỂM TRA SAU MỖI FEATURE

Không chỉ hỏi:

> X là gì?

Ưu tiên:

- Tại sao?
- Khi nào?
- Nếu không có thì sao?
- Module nào bị ảnh hưởng?
- Data nào thay đổi?
- Feature này nối với Feature nào?
- Nếu database sai thì hậu quả gì?
- Nếu module không tích hợp thì chuyện gì xảy ra?

---

# 34. CHECK KIẾN THỨC THEO MỨC 3/5

Một kiến thức đạt 3/5 khi:

- không nhìn notes;
- không nhìn definition;
- vẫn giải thích được bằng lời mình;
- biết nó xuất hiện ở đâu trong app.

Ví dụ:

> Goods Receipt là gì?

Câu trả lời đạt 3/5 không chỉ là định nghĩa.

Phải nói được:

> Trong ABC Mini ERP, Goods Receipt xảy ra khi Supplier giao hàng. Khi tôi bấm Receive Goods, hệ thống ghi nhận hàng thực tế vào kho và Inventory tăng.

---

# 35. MỨC 4/5 TRONG PROJECT

Đạt 4/5 khi có thể:

- tự thiết kế case khác;
- thay đổi rule;
- xử lý edge case;
- áp dụng kiến thức vào Feature mới.

Ví dụ:

> Nếu Supplier giao thiếu 5 laptop thì hệ thống xử lý sao?

Nếu tự phân tích được:

→ đang tiến gần 4/5.

---

# 36. KHI NÀO ĐƯỢC SANG ACTION TIẾP THEO?

Chỉ khi CORE của Action hiện tại đạt:

## Product

- Feature chạy.
- Happy Path pass.
- Database đúng cơ bản.

## Understanding

- Giải thích được nghiệp vụ.
- Giải thích được Data Flow.
- Mức hiểu ≥ 3/5.

## Checkpoint

- Đã cập nhật.

Không cần Feature hoàn hảo 100%.

---

# 37. KHI NÀO ĐƯỢC SANG KR TIẾP THEO?

Không dựa vào:

> Tôi đã dành đủ số ngày.

Dựa vào:

> Điều kiện KR đã đạt chưa?

Ví dụ KR3:

- Core Flow chạy.
- P2P chạy.
- O2C chạy.
- Inventory thay đổi đúng.
- AP/AR hoạt động.
- Payment hoạt động.
- End-to-End Test pass.
- Có thể tự giải thích.

Nếu chưa:

→ chưa đóng KR3.

---

# 38. DEFINITION OF DONE — KR1

KR1 đã hoàn thành khi:

- [x] ERP ≥ 3/5.
- [x] Integration ≥ 3/5.
- [x] Tự giải thích ERP.
- [x] Có ERP Overview.
- [x] Có case Integration.

---

# 39. DEFINITION OF DONE — KR2

KR2 đã hoàn thành khi:

- [x] GL ≥ 3/5.
- [x] AP ≥ 3/5.
- [x] AR ≥ 3/5.
- [x] Finance Core ≥ 3/5.
- [x] Hiểu Asset cơ bản.
- [x] Hiểu Cash/Bank cơ bản.
- [x] Có Finance Architecture.
- [x] Có Q&A chéo.
- [x] Đã kiểm chứng kiến thức chính.

---

# 40. DEFINITION OF DONE — KR3

KR3 hoàn thành khi:

- [ ] Project chạy.
- [ ] PostgreSQL hoạt động.
- [ ] Supplier hoạt động.
- [ ] Customer hoạt động.
- [ ] Product hoạt động.
- [ ] Purchase Order hoạt động.
- [ ] Goods Receipt hoạt động.
- [ ] Inventory cập nhật.
- [ ] Vendor Invoice hoạt động.
- [ ] AP hoạt động.
- [ ] Vendor Payment hoạt động.
- [ ] Sales Order hoạt động.
- [ ] Delivery hoạt động.
- [ ] Customer Invoice hoạt động.
- [ ] AR hoạt động.
- [ ] Customer Payment hoạt động.
- [ ] End-to-End Test pass.
- [ ] Tự giải thích được Business Flow.

---

# 41. DEFINITION OF DONE — KR4

KR4 hoàn thành khi:

- [ ] Finance Integration hoàn thành.
- [ ] GL hoặc Accounting Transactions View hoạt động.
- [ ] Dashboard hoạt động.
- [ ] ERD Level 3 hoàn thành.
- [ ] Phân tích được ERD.
- [ ] P2P demo được.
- [ ] O2C demo được.
- [ ] Có ít nhất 3 sơ đồ.
- [ ] Brain Dump hoàn thành.
- [ ] Báo cáo ≥ 5 A4.
- [ ] Slide demo hoàn thành.
- [ ] Final Demo hoạt động.
- [ ] Final Q&A đạt.

---

# 42. QUY TRÌNH TẠO BÁO CÁO

Không viết báo cáo trước khi hiểu project.

Luồng:

```text
Build
↓
Test
↓
Explain
↓
Diagram
↓
Brain Dump
↓
Outline
↓
Report
```

Không:

```text
AI viết
↓
Copy
↓
Học thuộc
```

---

# 43. QUY TRÌNH TẠO ERD

Không chốt ERD Level 3 quá sớm.

Đi theo:

```text
Business Requirement
↓
Entity
↓
Database Table
↓
PK/FK
↓
Relationship
↓
Code chạy
↓
ERD Level 3
```

Sau khi database ổn:

→ mới vẽ ERD chính thức.

---

# 44. QUY TRÌNH TẠO SLIDE

Slide chỉ làm sau khi:

- sản phẩm đã có flow;
- ERD đã tương đối ổn;
- biết demo gì.

Slide tập trung:

```text
Problem
↓
Solution
↓
Business Flow
↓
Architecture
↓
ERP Integration
↓
Demo
↓
Value
```

---

# 45. QUY TẮC NẾU BẮT ĐẦU THẤY NGÁN

Nếu cảm thấy:

> Có quá nhiều kiến thức.

Không mở roadmap và nhìn toàn bộ.

Chỉ hỏi:

> Feature tiếp theo mình cần làm là gì?

Ví dụ:

```text
Hôm nay:
Create Supplier
```

Chỉ tập trung Action đó.

---

# 46. QUY TẮC NẾU CẢM THẤY KHÔNG BIẾT MÌNH HỌC ĐỂ LÀM GÌ

Quay lại Objective:

> Tôi đang xây ABC Mini ERP.

Mỗi kiến thức phải trả lời:

> Nó giúp sản phẩm của tôi làm được gì?

Nếu không trả lời được:

→ có thể chưa cần học.

---

# 47. BỨC TRANH THỰC THI TỔNG THỂ

```text
OBJECTIVE
    │
    ↓
ABC MINI ERP
    │
    ↓
KR
    │
    ↓
Action
    │
    ↓
Feature
    │
    ↓
Business Question
    │
    ↓
Build
    │
    ├──→ Gặp lỗ hổng
    │       ↓
    │      Learn
    │       ↓
    └──── Continue Build
            ↓
           Run
            ↓
           Test
            ↓
         Explain
            ↓
          Verify
            ↓
        Checkpoint
            ↓
       Action tiếp theo
```

---

# 48. ĐÍCH CUỐI CÙNG CỦA CÁCH THỰC THI NÀY

Không phải:

> Tôi đã xem rất nhiều tài liệu ERP.

Không phải:

> Tôi nhớ nhiều thuật ngữ.

Mà là:

> **Tôi có thể mở ABC Mini ERP, thực hiện một nghiệp vụ, giải thích dữ liệu đang thay đổi ở đâu, module nào tham gia, Finance bị ảnh hưởng thế nào và tại sao hệ thống cần Integration.**

Khi đó:

```text
Code
+
Database
+
Business Process
+
ERP Knowledge
+
Finance Knowledge
+
ERD
+
Demo
```

không còn là những phần tách biệt.

Chúng trở thành:

> **một project duy nhất mà tôi vừa xây vừa học.**