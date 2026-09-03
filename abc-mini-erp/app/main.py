from fastapi import FastAPI
from sqlalchemy import text
from database.connection import engine
from pydantic import BaseModel 
from sqlalchemy.exc import IntegrityError

# MASTER DATA

## LẤY DỮ LIỆU TỪ DATABASE
app = FastAPI(
    title = "ABC Mini ERP",
    version = "0.1.0",
)

## GET
@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "ABC Mini ERP is runnning",
    }


@app.get("/suppliers")
def get_suppliers():
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM suppliers ORDER BY supplier_id")
        )

        suppliers = [
            dict(row._mapping)
            for row in result
        ]

    return suppliers


@app.get("/customers")
def get_customers():
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM customers ORDER BY customer_id")
        )

        customers = [
            dict(row._mapping)
            for row in result
        ]

    return customers

@app.get("/products")
def get_products():
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM products ORDER BY product_id")
        )

        products = [
            dict(row._mapping)
            for row in result
        ]

    return products

    


## CLIENT NHẬP DỮ LIỆU VÀO DATABASE

### Pydantic schema kiểm tra kiểu dữ liệu trước khi đưa vào DB
class SupplierCreate (BaseModel):
    supplier_name: str
    address: str | None = None
    phone: str | None = None

class CustomerCreate (BaseModel):
    customer_name: str
    address: str | None = None
    phone: str | None = None

class ProductCreate (BaseModel):
    product_name: str
    current_sale_price: float

## POST
@app.post("/suppliers")
def create_supplier(supplier: SupplierCreate):
    with engine.begin() as conn:
        result = conn.execute(
            text (""" 
                        INSERT INTO suppliers (supplier_name, address, phone)
                        VALUES (:supplier_name, :address, :phone)
                        RETURNING supplier_id
                    """),
            {
                "supplier_name": supplier.supplier_name,
                "address": supplier.address,
                "phone": supplier.phone,
            }
        )
        supplier_id = result.scalar()

    return {
        "message": "Supplier created successfully",
        "supplier_id": supplier_id,
    }

@app.post("/customers")
def create_customer(customer: CustomerCreate):
    with engine.begin() as conn:
        result = conn.execute(
            text (""" INSERT INTO customers (customer_name, address, phone)
                      VALUES (:customer_name, :address, :phone)
                      RETURNING customer_id
                    """),
            {
                "customer_name": customer.customer_name,
                "address": customer.address,
                "phone": customer.phone
            }
        )
        customer_id = result.scalar()

    return {
        "message": "Customer created successfully",
        "customer_id": customer_id
    }

@app.post("/products")
def create_product(product: ProductCreate):
    with engine.begin() as conn:
        result = conn.execute(
            text (""" INSERT INTO products (product_name, current_sale_price)
                      VALUES (:product_name, :current_sale_price)
                      RETURNING product_id
                    """),
            {
                "product_name": product.product_name,
                "current_sale_price": product.current_sale_price,
            }
        )
        product_id = result.scalar()

    return {
        "message": "Product created successfully",
        "product_id": product_id
    }


## SEARCH

@app.get("/products/search")
def search_product(name: str):
    with engine.connect() as conn:
        result = conn.execute(
            text (
                """ 
                SELECT * 
                FROM products 
                WHERE product_name ILIKE :name
                ORDER BY product_id
                """
                ),
            {
                "name": f"%{name}%"
            }
        )

        products = [
            dict(row._mapping)
            for row in result
        ]

    return products


@app.get("/customers/search")
def search_customer(name: str):
    with engine.connect() as conn:
        result = conn.execute(
            text (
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


@app.get("/suppliers/search")
def search_supplier(name: str):
    with engine.connect() as conn:
        result = conn.execute(
            text (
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

# PURCHASING

## ENDPOINT GET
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
                LEFT JOIN suppliers s ON po.supplier_id = s.supplier_id
                ORDER BY po.purchase_order_id
                """
            )
        )

        purchase_orders = [
            dict(row._mapping)
            for row in result
        ]

    return purchase_orders


@app.get("/purchase-orders/{purchase_order_id}")
def get_purchase_orders_detail(purchase_order_id: int):
    with engine.connect() as conn:
        result = conn.execute(
            text (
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
                JOIN suppliers s
                    ON po.supplier_id = s.supplier_id
                JOIN purchase_order_items poi
                    ON po.purchase_order_id = poi.purchase_order_id
                JOIN products p
                    ON poi.product_id = p.product_id
                WHERE po.purchase_order_id = :purchase_order_id
                ORDER BY poi.purchase_order_item_id                
                """
            ),
            {
                "purchase_order_id": purchase_order_id
            }
        )

        items = [
            dict(row._mapping)
            for row in result
        ]

    return items

## POST

### PYDANTIC FOR PURCHASE ORDER
class PurchaseOrderCreate(BaseModel):
    supplier_id: int
    status: str

@app.post("/purchase-orders")
def create_purchase_order(purchase_order: PurchaseOrderCreate):
    with engine.begin() as conn:
        result = conn.execute(
            text (
                """
                INSERT INTO purchase_orders (supplier_id, order_date, status)
                VALUES (:supplier_id, CURRENT_TIMESTAMP, :status)
                RETURNING purchase_order_id
                """
            ),
            {
                "supplier_id": purchase_order.supplier_id,
                "status": purchase_order.status,
            }
        )

        purchase_order_id = result.scalar()

    return {
        "message": "Purchase order created successfully",
        "purchase_order_id": purchase_order_id
    }


### PYDANTIC FOR PURCHASE ORDER DETAIL
class PurchaseOrderItemCreate (BaseModel):
    product_id: int
    quantity: int
    purchase_price: int


@app.post("/purchase-orders/{purchase_order_id}/items")
def create_purchase_order_item (
    purchase_order_id: int,
    item: PurchaseOrderItemCreate
):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""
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
                """),
                {
                    "purchase_order_id": purchase_order_id,
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "purchase_price": item.purchase_price,
                }
            )

            purchase_order_item_id = result.scalar()

    except IntegrityError:
        return {
            "message": "Product already exists in this purchase order"
        }

## Purchase Order Status Update
class PurchaseOrderStatusUpdate(BaseModel):
    status: str

@app.put("/purchase-orders/{purchase_order_id}/status")
def update_purchase_order_status(
    purchase_order_id: int,
    status_update: PurchaseOrderStatusUpdate
):
    with engine.begin() as conn:
        result = conn.execute(
            # xem trang thai hien tai
            text("""
                SELECT status
                FROM purchase_orders
                WHERE purchase_order_id = :purchase_order_id
            """),
            {
                "purchase_order_id": purchase_order_id
            }
        )

        # lấy trạng thái hiện tại
        current_status = result.scalar()

        # kiểm tra rule chuyển trạng thái
        allowed_transitions = {
            "DRAFT": ["CONFIRMED", "CANCELLED"],
            "CONFIRMED": ["RECEIVED", "CANCELLED"],
            "RECEIVED": [],
            "CANCELLED": [],
        }

        # kiểm tra trạng thái mới có hợp lệ không
        new_status = status_update.status.upper()

        # thêm điều kiện
        if new_status not in allowed_transitions.get(current_status, []):
            return {
                "message": "Invalid status transition",
                "current_status": current_status,
                "requested_status": new_status
            }

        # thực sự UPDATE trạng thái trong database khi transition hợp lệ
        conn.execute(
            text("""
                UPDATE purchase_orders
                SET status = :new_status
                WHERE purchase_order_id = :purchase_order_id
            """),
            {
                "new_status": new_status,
                "purchase_order_id": purchase_order_id
            }
        )

    return {
        "message": "Purchase order status updated successfully",
        "purchase_order_id": purchase_order_id,
        "status": new_status
    }

    