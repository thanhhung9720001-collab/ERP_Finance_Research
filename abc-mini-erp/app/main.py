# ============================================================
# 1. IMPORT THƯ VIỆN
# ============================================================

# FastAPI: dùng để xây dựng REST API
from fastapi import FastAPI

# text(): dùng để viết và thực thi câu lệnh SQL thuần thông qua SQLAlchemy
from sqlalchemy import text

# engine: đối tượng quản lý kết nối tới PostgreSQL
from database.connection import engine

# BaseModel: dùng để tạo Pydantic schema kiểm tra dữ liệu đầu vào
from pydantic import BaseModel

# IntegrityError: bắt lỗi liên quan tới constraint trong database
# Ví dụ: UNIQUE, FOREIGN KEY, CHECK...
from sqlalchemy.exc import IntegrityError


# ============================================================
# 2. KHỞI TẠO FASTAPI APPLICATION
# ============================================================

# Tạo ứng dụng FastAPI
app = FastAPI(
    title="ABC Mini ERP",
    version="0.1.0",
)


# ============================================================
# 3. HEALTH CHECK
# ============================================================

# Endpoint dùng để kiểm tra backend có đang hoạt động hay không
@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "ABC Mini ERP is runnning",
    }


# ============================================================
# 4. MASTER DATA
# ============================================================

# Master Data hiện gồm:
# - Suppliers
# - Customers
# - Products


# ============================================================
# 4.1. GET SUPPLIERS
# ============================================================

# GET /suppliers
# Lấy toàn bộ danh sách nhà cung cấp từ database
@app.get("/suppliers")
def get_suppliers():

    # Mở kết nối tới database
    # engine.connect() phù hợp với thao tác đọc dữ liệu
    with engine.connect() as conn:

        # Thực thi câu lệnh SQL
        result = conn.execute(
            text(
                "SELECT * FROM suppliers ORDER BY supplier_id"
            )
        )

        # SQLAlchemy trả kết quả dưới dạng Row
        # row._mapping chuyển Row sang dạng mapping
        # dict() chuyển mapping thành Python dictionary
        suppliers = [
            dict(row._mapping)
            for row in result
        ]

    # FastAPI tự chuyển list/dict thành JSON response
    return suppliers


# ============================================================
# 4.2. GET CUSTOMERS
# ============================================================

# GET /customers
# Lấy toàn bộ danh sách khách hàng
@app.get("/customers")
def get_customers():

    with engine.connect() as conn:

        result = conn.execute(
            text(
                "SELECT * FROM customers ORDER BY customer_id"
            )
        )

        # Chuyển từng dòng dữ liệu thành dictionary
        customers = [
            dict(row._mapping)
            for row in result
        ]

    return customers


# ============================================================
# 4.3. GET PRODUCTS
# ============================================================

# GET /products
# Lấy toàn bộ danh sách sản phẩm
@app.get("/products")
def get_products():

    with engine.connect() as conn:

        result = conn.execute(
            text(
                "SELECT * FROM products ORDER BY product_id"
            )
        )

        products = [
            dict(row._mapping)
            for row in result
        ]

    return products


# ============================================================
# 5. PYDANTIC SCHEMA - MASTER DATA
# ============================================================

# Pydantic schema đóng vai trò kiểm tra dữ liệu
# mà client gửi lên trước khi dữ liệu được xử lý.


# Schema dữ liệu khi tạo Supplier
class SupplierCreate(BaseModel):

    # Bắt buộc nhập
    supplier_name: str

    # Có thể không nhập
    address: str | None = None
    phone: str | None = None


# Schema dữ liệu khi tạo Customer
class CustomerCreate(BaseModel):

    customer_name: str
    address: str | None = None
    phone: str | None = None


# Schema dữ liệu khi tạo Product
class ProductCreate(BaseModel):

    product_name: str
    current_sale_price: float


# ============================================================
# 6. POST MASTER DATA
# ============================================================


# ============================================================
# 6.1. CREATE SUPPLIER
# ============================================================

# POST /suppliers
# Tạo một nhà cung cấp mới
@app.post("/suppliers")
def create_supplier(supplier: SupplierCreate):

    # engine.begin() mở transaction
    # Nếu không có lỗi -> tự COMMIT
    # Nếu có lỗi -> tự ROLLBACK
    with engine.begin() as conn:

        result = conn.execute(
            text(
                """
                INSERT INTO suppliers (
                    supplier_name,
                    address,
                    phone
                )
                VALUES (
                    :supplier_name,
                    :address,
                    :phone
                )
                RETURNING supplier_id
                """
            ),
            {
                # Truyền dữ liệu từ Pydantic object vào SQL
                "supplier_name": supplier.supplier_name,
                "address": supplier.address,
                "phone": supplier.phone,
            }
        )

        # RETURNING supplier_id trả về ID vừa được database tạo
        # scalar() lấy một giá trị đơn
        supplier_id = result.scalar()

    return {
        "message": "Supplier created successfully",
        "supplier_id": supplier_id,
    }


# ============================================================
# 6.2. CREATE CUSTOMER
# ============================================================

# POST /customers
@app.post("/customers")
def create_customer(customer: CustomerCreate):

    with engine.begin() as conn:

        result = conn.execute(
            text(
                """
                INSERT INTO customers (
                    customer_name,
                    address,
                    phone
                )
                VALUES (
                    :customer_name,
                    :address,
                    :phone
                )
                RETURNING customer_id
                """
            ),
            {
                "customer_name": customer.customer_name,
                "address": customer.address,
                "phone": customer.phone,
            }
        )

        customer_id = result.scalar()

    return {
        "message": "Customer created successfully",
        "customer_id": customer_id,
    }


# ============================================================
# 6.3. CREATE PRODUCT
# ============================================================

# POST /products
@app.post("/products")
def create_product(product: ProductCreate):

    with engine.begin() as conn:

        result = conn.execute(
            text(
                """
                INSERT INTO products (
                    product_name,
                    current_sale_price
                )
                VALUES (
                    :product_name,
                    :current_sale_price
                )
                RETURNING product_id
                """
            ),
            {
                "product_name": product.product_name,
                "current_sale_price": product.current_sale_price,
            }
        )

        product_id = result.scalar()

    return {
        "message": "Product created successfully",
        "product_id": product_id,
    }


# ============================================================
# 7. SEARCH MASTER DATA
# ============================================================

# ILIKE của PostgreSQL:
# - tìm kiếm chuỗi
# - không phân biệt chữ hoa/chữ thường
#
# Ví dụ:
# name = "dell"
# f"%{name}%" -> "%dell%"
#
# Có nghĩa là tìm những tên có chứa từ "dell"


# ============================================================
# 7.1. SEARCH PRODUCT
# ============================================================

# Ví dụ:
# GET /products/search?name=dell
@app.get("/products/search")
def search_product(name: str):

    with engine.connect() as conn:

        result = conn.execute(
            text(
                """
                SELECT *
                FROM products
                WHERE product_name ILIKE :name
                ORDER BY product_id
                """
            ),
            {
                # % cho phép tìm chuỗi xuất hiện ở bất kỳ vị trí nào
                "name": f"%{name}%"
            }
        )

        products = [
            dict(row._mapping)
            for row in result
        ]

    return products


# ============================================================
# 7.2. SEARCH CUSTOMER
# ============================================================

# Ví dụ:
# GET /customers/search?name=nguyen
@app.get("/customers/search")
def search_customer(name: str):

    with engine.connect() as conn:

        result = conn.execute(
            text(
                """
                SELECT *
                FROM customers
                WHERE customer_name ILIKE :name
                ORDER BY customer_id
                """
            ),
            {
                "name": f"%{name}%"
            }
        )

        customers = [
            dict(row._mapping)
            for row in result
        ]

    return customers


# ============================================================
# 7.3. SEARCH SUPPLIER
# ============================================================

# Ví dụ:
# GET /suppliers/search?name=asus
@app.get("/suppliers/search")
def search_supplier(name: str):

    with engine.connect() as conn:

        result = conn.execute(
            text(
                """
                SELECT *
                FROM suppliers
                WHERE supplier_name ILIKE :name
                ORDER BY supplier_id
                """
            ),
            {
                "name": f"%{name}%"
            }
        )

        suppliers = [
            dict(row._mapping)
            for row in result
        ]

    return suppliers


# ============================================================
# 8. PURCHASING
# ============================================================

# Purchasing hiện gồm:
#
# purchase_orders
#       |
#       | 1 - N
#       v
# purchase_order_items
#
# Một Purchase Order thuộc một Supplier.
# Một Purchase Order có thể chứa nhiều Product.


# ============================================================
# 8.1. GET PURCHASE ORDERS
# ============================================================

# GET /purchase-orders
# Lấy danh sách Purchase Order
@app.get("/purchase-orders")
def get_purchase_orders():

    with engine.connect() as conn:

        result = conn.execute(
            text(
                """
                SELECT
                    po.purchase_order_id,
                    s.supplier_name,
                    po.order_date,
                    po.status
                FROM purchase_orders po

                -- Kết nối PO với Supplier
                LEFT JOIN suppliers s
                    ON po.supplier_id = s.supplier_id

                ORDER BY po.purchase_order_id
                """
            )
        )

        purchase_orders = [
            dict(row._mapping)
            for row in result
        ]

    return purchase_orders


# ============================================================
# 8.2. GET PURCHASE ORDER DETAIL
# ============================================================

# GET /purchase-orders/{purchase_order_id}
#
# Ví dụ:
# GET /purchase-orders/1
#
# Lấy thông tin chi tiết của một PO và các sản phẩm bên trong PO
@app.get("/purchase-orders/{purchase_order_id}")
def get_purchase_orders_detail(purchase_order_id: int):

    with engine.connect() as conn:

        result = conn.execute(
            text(
                """
                SELECT
                    po.purchase_order_id,
                    s.supplier_name,
                    po.order_date,
                    po.status,
                    p.product_name,
                    poi.quantity,
                    poi.purchase_price

                FROM purchase_orders po

                -- Lấy Supplier của PO
                JOIN suppliers s
                    ON po.supplier_id = s.supplier_id

                -- Lấy các dòng sản phẩm của PO
                JOIN purchase_order_items poi
                    ON po.purchase_order_id = poi.purchase_order_id

                -- Lấy tên sản phẩm
                JOIN products p
                    ON poi.product_id = p.product_id

                -- Chỉ lấy PO mà client yêu cầu
                WHERE po.purchase_order_id = :purchase_order_id

                ORDER BY poi.purchase_order_item_id
                """
            ),
            {
                # Gán giá trị path parameter vào SQL parameter
                "purchase_order_id": purchase_order_id
            }
        )

        items = [
            dict(row._mapping)
            for row in result
        ]

    return items


# ============================================================
# 9. CREATE PURCHASE ORDER
# ============================================================


# ============================================================
# 9.1. PYDANTIC SCHEMA - PURCHASE ORDER
# ============================================================

# Dữ liệu client phải gửi khi tạo một PO
class PurchaseOrderCreate(BaseModel):

    # PO thuộc Supplier nào
    supplier_id: int

    # Trạng thái ban đầu của PO
    status: str


# ============================================================
# 9.2. POST PURCHASE ORDER
# ============================================================

# POST /purchase-orders
@app.post("/purchase-orders")
def create_purchase_order(purchase_order: PurchaseOrderCreate):

    with engine.begin() as conn:

        result = conn.execute(
            text(
                """
                INSERT INTO purchase_orders (
                    supplier_id,
                    order_date,
                    status
                )
                VALUES (
                    :supplier_id,

                    -- PostgreSQL tự lấy thời gian hiện tại
                    CURRENT_TIMESTAMP,

                    :status
                )
                RETURNING purchase_order_id
                """
            ),
            {
                "supplier_id": purchase_order.supplier_id,
                "status": purchase_order.status,
            }
        )

        # Lấy ID của Purchase Order vừa được tạo
        purchase_order_id = result.scalar()

    return {
        "message": "Purchase order created successfully",
        "purchase_order_id": purchase_order_id,
    }


# ============================================================
# 10. PURCHASE ORDER ITEMS
# ============================================================


# ============================================================
# 10.1. PYDANTIC SCHEMA - PURCHASE ORDER ITEM
# ============================================================

# Dữ liệu cần gửi khi thêm một Product vào Purchase Order
class PurchaseOrderItemCreate(BaseModel):

    # Product nào được mua
    product_id: int

    # Số lượng mua
    quantity: int

    # Giá mua tại thời điểm đặt hàng
    purchase_price: int


# ============================================================
# 10.2. ADD ITEM TO PURCHASE ORDER
# ============================================================

# POST /purchase-orders/{purchase_order_id}/items
#
# Ví dụ:
# POST /purchase-orders/1/items
#
# Thêm một Product vào PO số 1
@app.post("/purchase-orders/{purchase_order_id}/items")
def create_purchase_order_item(
    purchase_order_id: int,
    item: PurchaseOrderItemCreate
):

    try:

        # Vì đây là thao tác INSERT nên dùng engine.begin()
        with engine.begin() as conn:

            result = conn.execute(
                text(
                    """
                    INSERT INTO purchase_order_items (
                        purchase_order_id,
                        product_id,
                        quantity,
                        purchase_price
                    )
                    VALUES (
                        :purchase_order_id,
                        :product_id,
                        :quantity,
                        :purchase_price
                    )
                    RETURNING purchase_order_item_id
                    """
                ),
                {
                    # purchase_order_id lấy từ URL
                    "purchase_order_id": purchase_order_id,

                    # Các dữ liệu còn lại lấy từ request body
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "purchase_price": item.purchase_price,
                }
            )

            # Lấy ID của dòng Purchase Order Item vừa được tạo
            purchase_order_item_id = result.scalar()

    # Nếu vi phạm database constraint
    # Ví dụ UNIQUE (purchase_order_id, product_id)
    except IntegrityError:

        return {
            "message": "Product already exists in this purchase order"
        }


# ============================================================
# 11. PURCHASE ORDER STATUS
# ============================================================


# ============================================================
# 11.1. PYDANTIC SCHEMA - STATUS UPDATE
# ============================================================

# Client chỉ cần gửi trạng thái mới
class PurchaseOrderStatusUpdate(BaseModel):
    status: str


# ============================================================
# 11.2. UPDATE PURCHASE ORDER STATUS
# ============================================================

# PUT /purchase-orders/{purchase_order_id}/status
#
# Ví dụ:
# PUT /purchase-orders/1/status
#
# Body:
# {
#     "status": "CONFIRMED"
# }
@app.put("/purchase-orders/{purchase_order_id}/status")
def update_purchase_order_status(
    purchase_order_id: int,
    status_update: PurchaseOrderStatusUpdate
):

    # Vì có UPDATE database nên sử dụng transaction
    with engine.begin() as conn:

        # ----------------------------------------------------
        # BƯỚC 1: LẤY TRẠNG THÁI HIỆN TẠI
        # ----------------------------------------------------

        result = conn.execute(
            text(
                """
                SELECT status
                FROM purchase_orders
                WHERE purchase_order_id = :purchase_order_id
                """
            ),
            {
                "purchase_order_id": purchase_order_id
            }
        )

        # scalar() lấy giá trị status duy nhất
        current_status = result.scalar()


        # ----------------------------------------------------
        # BƯỚC 2: KHAI BÁO BUSINESS RULE
        # ----------------------------------------------------

        # Các trạng thái được phép chuyển trong V1
        allowed_transitions = {

            # PO đang DRAFT
            # có thể Confirm hoặc Cancel
            "DRAFT": [
                "CONFIRMED",
                "CANCELLED"
            ],

            # PO đã Confirm
            # có thể Received hoặc Cancel
            "CONFIRMED": [
                "RECEIVED",
                "CANCELLED"
            ],

            # Trạng thái cuối
            "RECEIVED": [],

            # Trạng thái cuối
            "CANCELLED": [],
        }


        # ----------------------------------------------------
        # BƯỚC 3: CHUẨN HÓA TRẠNG THÁI MỚI
        # ----------------------------------------------------

        # Ví dụ:
        # confirmed -> CONFIRMED
        new_status = status_update.status.upper()


        # ----------------------------------------------------
        # BƯỚC 4: KIỂM TRA TRANSITION
        # ----------------------------------------------------

        # allowed_transitions.get(current_status, [])
        #
        # lấy danh sách trạng thái được phép chuyển từ
        # trạng thái hiện tại.
        #
        # Nếu new_status không nằm trong danh sách đó
        # -> transition không hợp lệ.
        if new_status not in allowed_transitions.get(
            current_status,
            []
        ):
            return {
                "message": "Invalid status transition",
                "current_status": current_status,
                "requested_status": new_status,
            }


        # ----------------------------------------------------
        # BƯỚC 5: UPDATE DATABASE
        # ----------------------------------------------------

        # Chỉ chạy câu UPDATE nếu transition hợp lệ
        conn.execute(
            text(
                """
                UPDATE purchase_orders
                SET status = :new_status
                WHERE purchase_order_id = :purchase_order_id
                """
            ),
            {
                "new_status": new_status,
                "purchase_order_id": purchase_order_id,
            }
        )


    # --------------------------------------------------------
    # BƯỚC 6: TRẢ RESPONSE
    # --------------------------------------------------------

    return {
        "message": "Purchase order status updated successfully",
        "purchase_order_id": purchase_order_id,
        "status": new_status,
    }