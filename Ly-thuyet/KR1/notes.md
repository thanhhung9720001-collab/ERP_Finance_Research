\### Kết quả Action 1.1 + 1.2



\- Trước ERP: các phòng ban có thể dùng dữ liệu riêng, dẫn đến dữ liệu không đồng bộ, trao đổi chậm và khó phối hợp.

\- Sau ERP: các bộ phận dùng dữ liệu và quy trình có liên kết với nhau.

\- ERP không chỉ là "dùng chung một phần mềm", mà giá trị chính nằm ở shared data và integrated processes.

\- Enterprise = doanh nghiệp/tổ chức.

\- Resource = các nguồn lực của doanh nghiệp.

\- Planning = lập kế hoạch và điều phối nguồn lực.



\*\*Tự đánh giá ERP hiện tại: 3/5\*\*

\---



\### Kết quả Action 1.3 — Các module ERP chính



| Module | Chức năng theo cách tôi hiểu |

|---|---|

| Sales | Quản lý quá trình bán hàng. |

| Purchasing / Procurement | Quản lý doanh nghiệp mua gì, mua bao nhiêu và mua từ nhà cung cấp nào. |

| Inventory | Quản lý hàng tồn kho, số lượng còn/hết và cập nhật số lượng trong quá trình nhập – xuất kho. |

| Finance | Quản lý tiền và các giao dịch tài chính của doanh nghiệp, theo dõi tình hình thu – chi và lời/lỗ. |

| HR | Quản lý nhân viên, lương, chính sách và phúc lợi liên quan đến nhân sự. |

| Manufacturing | Quản lý quá trình sản xuất của doanh nghiệp. |



\### Kết quả Action 1.4 — Shared Data và Integration



\*\*Shared Data\*\* là dữ liệu được các module liên quan cùng sử dụng theo quyền phù hợp. Ví dụ gồm thông tin sản phẩm, số lượng, khách hàng, nhà cung cấp, giá trị giao dịch và trạng thái nhận hàng.



\*\*Integration\*\* là việc dữ liệu và các bước nghiệp vụ giữa các module được kết nối có hệ thống. Khi một module thực hiện nghiệp vụ hoặc cập nhật trạng thái, các module liên quan có thể nhận dữ liệu và tiếp tục xử lý phần việc tương ứng.



Shared Data tập trung vào \*\*dữ liệu nào được dùng chung\*\*; Integration tập trung vào \*\*các module và bước nghiệp vụ liên kết với nhau như thế nào\*\*.



\#### Case 1 — Bán một laptop



\- Sales ghi nhận khách hàng, sản phẩm, số lượng, giá và đơn bán.

\- Nếu khách mới đặt hàng, Inventory có thể giữ chỗ sản phẩm. Khi sản phẩm được giao, tồn kho vật lý mới giảm.

\- Nếu khách thanh toán ngay, Finance theo dõi khoản thanh toán và tiền nhận được.

\- Nếu khách chưa thanh toán, Finance theo dõi công nợ khách hàng.



Luồng nghiệp vụ:



```text

Sales

→ Inventory

→ Finance

```



\#### Case 2 — Mua 20 laptop



\- Purchasing tạo đơn mua, gồm sản phẩm, số lượng, nhà cung cấp, giá và điều kiện giao hàng.

\- Khi Inventory xác nhận đã nhận đủ 20 laptop, số lượng tồn kho tăng thêm 20.

\- Finance nhận thông tin liên quan để theo dõi hóa đơn, số tiền phải trả, nhà cung cấp và hạn thanh toán.

\- Purchasing sử dụng trạng thái nhận hàng từ Inventory để theo dõi việc hoàn thành đơn mua.



Luồng nghiệp vụ:



```text

Purchasing

→ Inventory

→ Finance

```



\*\*Tự đánh giá ERP Integration: 3/5\*\*



\---



\### Kết quả Action 1.5 — ERP Overview



Tôi đã tự vẽ một sơ đồ ERP Overview gồm sáu module:



\- Sales

\- Purchasing/Procurement

\- Inventory

\- Finance

\- HR

\- Manufacturing



Các module được nối với Shared Data để thể hiện rằng chúng thuộc cùng một hệ thống và có thể sử dụng dữ liệu liên quan theo quyền phù hợp.



Tôi cũng tạo một sơ đồ minh họa Integration bằng case bán laptop:



```text

Sales

&#x20; │ Đơn bán

&#x20; ▼

Inventory

&#x20; │ Dữ liệu xuất/giao hàng

&#x20; ▼

Finance

&#x20; │

&#x20; └── Theo dõi công nợ hoặc thanh toán

```



Sơ đồ giúp tôi hiểu rằng Integration không có nghĩa mọi module đều phải kết nối trực tiếp với nhau. Các module chỉ liên kết khi dữ liệu hoặc bước nghiệp vụ có liên quan.



\*\*Output đã tạo:\*\*



\- \[x] Sơ đồ ERP Overview

\- \[x] Sơ đồ Integration — Bán laptop



\*\*Tự đánh giá ERP Overview: 3/5\*\*



\---



\### Kết quả Action 1.6 — Kiểm tra KR1



\#### 1. Vấn đề trước ERP



Trước ERP, mỗi bộ phận có thể sử dụng một bộ dữ liệu riêng. Điều này dẫn đến:



\- Dữ liệu không đồng bộ;

\- Thông tin bị nhập trùng;

\- Các bản ghi có thể khác nhau và khó xác định bản nào đúng;

\- Thông tin phải truyền thủ công giữa các bộ phận;

\- Một nghiệp vụ xảy ra ở bộ phận này nhưng bộ phận khác không biết kịp thời.



\#### 2. ERP giải quyết vấn đề như thế nào?



ERP giúp quản lý và liên kết nguồn lực, dữ liệu và quy trình nghiệp vụ trên phạm vi toàn doanh nghiệp.



Giá trị của ERP không chỉ nằm ở việc các bộ phận dùng cùng một phần mềm. Giá trị chính nằm ở:



```text

Dữ liệu được chia sẻ và thống nhất

\+

Các bước nghiệp vụ được kết nối có hệ thống

```



\#### 3. Data Silos và Shared Data



\*\*Data Silos\*\* là tình trạng dữ liệu bị giữ tách biệt trong từng bộ phận, khiến dữ liệu khó chia sẻ hoặc đồng bộ.



\*\*Shared Data\*\* là dữ liệu được các bộ phận hoặc module liên quan cùng sử dụng theo quyền phù hợp.



Có Shared Data chưa chắc đã có Integration tốt. Ví dụ, Sales và Inventory có thể cùng xem dữ liệu tồn kho, nhưng nếu vẫn phải gửi email để yêu cầu xử lý đơn bán thì quy trình chưa được tích hợp tốt.



\#### 4. Ranh giới giữa các module



\- Sales quản lý khách hàng, đơn bán và quá trình bán hàng.

\- Purchasing quản lý doanh nghiệp mua gì, mua bao nhiêu, từ ai và theo điều kiện nào.

\- Inventory quản lý hàng tồn kho và các hoạt động nhập–xuất kho.

\- Finance quản lý các ảnh hưởng tài chính, công nợ khách hàng, công nợ nhà cung cấp và thanh toán.

\- HR quản lý nhân viên và các vấn đề nhân sự.

\- Manufacturing quản lý quá trình sản xuất.



\#### 5. Finance nằm ở đâu trong ERP?



Finance là một phần của ERP, không phải toàn bộ ERP.



Sales cung cấp dữ liệu bán hàng; Purchasing cung cấp dữ liệu mua hàng; Inventory cung cấp dữ liệu nhập–xuất kho. Finance sử dụng các dữ liệu này để theo dõi công nợ, thanh toán và tạo thông tin tài chính hỗ trợ doanh nghiệp ra quyết định.



\#### 6. Kết quả kiểm tra



| Nội dung | Điểm |

|---|---:|

| ERP | 3/5 |

| Các module chính | 3/5 |

| Data Silos | 3/5 |

| Shared Data | 3/5 |

| ERP Integration | 3/5 |

| Finance trong ERP | 3/5 |

| ERP Overview | 3/5 |

| Oral explanation | 3/5 |



\#### 7. Trạng thái KR1



\- \[x] Đạt mức tối thiểu 3/5

\- \[x] Tự giải thích được ERP

\- \[x] Phân biệt được Shared Data và Integration

\- \[x] Tự phân tích được nghiệp vụ ảnh hưởng nhiều module

\- \[x] Tự vẽ được ERP Overview

\- \[x] Hoàn thành bài giải thích miệng



\### Việc tiếp theo



Bắt đầu \*\*KR2 — Finance Core\*\*, trước tiên là:



> \*\*Action 2.1 — Xác định Finance cần giải quyết những vấn đề và trả lời những câu hỏi nào cho doanh nghiệp.\*\*

