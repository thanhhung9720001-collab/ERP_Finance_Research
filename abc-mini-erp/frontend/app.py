import streamlit as st
import requests


# ============================================================
# 1. CẤU HÌNH CHUNG
# ============================================================

# Địa chỉ backend FastAPI mà Streamlit sẽ gọi tới
API_BASE_URL = "http://127.0.0.1:8000"

# Cấu hình giao diện trang
st.set_page_config(
    page_title="ABC Laptop Store",
    layout="wide"
)

# Tiêu đề chính của ứng dụng
st.title("ABC Laptop Store")


# ============================================================
# 2. SIDEBAR NAVIGATION
# ============================================================

# Menu điều hướng bên trái
page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Suppliers",
        "Customers",
        "Products",
        "Purchase Orders"
    ]
)


# ============================================================
# 3. KIỂM TRA KẾT NỐI BACKEND
# ============================================================

# Gửi HTTP GET request tới endpoint /health của FastAPI
response = requests.get(f"{API_BASE_URL}/health")

# Nếu backend trả về HTTP 200 thì xem như kết nối thành công
if response.status_code == 200:
    st.success("Backend connected")
else:
    st.error("Backend connection failed")


# ============================================================
# 4. DASHBOARD
# ============================================================

if page == "Dashboard":
    st.header("Dashboard")

    st.write("Welcome to ABC Laptop Store Mini ERP.")


# ============================================================
# 5. MASTER DATA - SUPPLIERS
# ============================================================

elif page == "Suppliers":
    st.header("Suppliers")

    # --------------------------------------------------------
    # 5.1. Lấy danh sách Supplier
    # --------------------------------------------------------

    # Gọi API GET /suppliers
    response = requests.get(f"{API_BASE_URL}/suppliers")

    # Chuyển JSON response thành dữ liệu Python
    suppliers = response.json()

    # Hiển thị danh sách supplier dưới dạng bảng
    st.dataframe(suppliers)


    # --------------------------------------------------------
    # 5.2. Form thêm Supplier
    # --------------------------------------------------------

    st.subheader("Add Supplier")

    # Nhập thông tin supplier
    supplier_name = st.text_input("Supplier Name")
    address = st.text_input("Address")
    phone = st.text_input("Phone")

    # Khi người dùng bấm nút Add Supplier
    if st.button("Add Supplier"):

        # Chuẩn bị dữ liệu gửi sang backend
        payload = {
            "supplier_name": supplier_name,
            "address": address,
            "phone": phone
        }

        # Gửi HTTP POST request tới FastAPI
        response = requests.post(
            f"{API_BASE_URL}/suppliers",
            json=payload
        )

        # Kiểm tra kết quả
        if response.status_code == 200:
            st.success("Supplier added successfully")
        else:
            st.error("Failed to add supplier")


# ============================================================
# 6. MASTER DATA - CUSTOMERS
# ============================================================

elif page == "Customers":
    st.header("Customers")

    # --------------------------------------------------------
    # 6.1. Lấy danh sách Customer
    # --------------------------------------------------------

    # Gọi API GET /customers
    response = requests.get(f"{API_BASE_URL}/customers")

    # Chuyển JSON response thành dữ liệu Python
    customers = response.json()

    # Hiển thị danh sách customer
    st.dataframe(customers)


    # --------------------------------------------------------
    # 6.2. Form thêm Customer
    # --------------------------------------------------------

    st.subheader("Add Customer")

    # Nhập thông tin customer
    customer_name = st.text_input("Customer Name")
    customer_address = st.text_input("Customer Address")
    customer_phone = st.text_input("Customer Phone")

    # Khi người dùng bấm nút Add Customer
    if st.button("Add Customer"):

        # Chuẩn bị dữ liệu gửi sang backend
        payload = {
            "customer_name": customer_name,
            "address": customer_address,
            "phone": customer_phone
        }

        # Gửi POST request tới FastAPI
        response = requests.post(
            f"{API_BASE_URL}/customers",
            json=payload
        )

        # Kiểm tra kết quả
        if response.status_code == 200:
            st.success("Customer added successfully")
        else:
            st.error("Failed to add customer")


# ============================================================
# 7. MASTER DATA - PRODUCTS
# ============================================================

elif page == "Products":
    st.header("Products")

    # --------------------------------------------------------
    # 7.1. Lấy danh sách Product
    # --------------------------------------------------------

    # Gọi API GET /products
    response = requests.get(f"{API_BASE_URL}/products")

    # Chuyển JSON response thành dữ liệu Python
    products = response.json()

    # Hiển thị danh sách product
    st.dataframe(products)


    # --------------------------------------------------------
    # 7.2. Form thêm Product
    # --------------------------------------------------------

    st.subheader("Add Product")

    # Nhập tên sản phẩm
    product_name = st.text_input("Product Name")

    # Nhập giá bán hiện tại
    current_sale_price = st.number_input(
        "Current Sale Price",
        min_value=0,
        step=100000
    )

    # Khi người dùng bấm Add Product
    if st.button("Add Product"):

        # Chuẩn bị dữ liệu gửi sang backend
        payload = {
            "product_name": product_name,
            "current_sale_price": current_sale_price
        }

        # Gửi POST request tới FastAPI
        response = requests.post(
            f"{API_BASE_URL}/products",
            json=payload
        )

        # Kiểm tra kết quả
        if response.status_code == 200:
            st.success("Product added successfully")
        else:
            st.error("Failed to add product")


# ============================================================
# 8. PURCHASING - PURCHASE ORDERS
# ============================================================

elif page == "Purchase Orders":
    st.header("Purchase Orders")


    # --------------------------------------------------------
    # 8.1. Danh sách Purchase Order
    # --------------------------------------------------------

    # Gọi API lấy danh sách Purchase Order
    response = requests.get(
        f"{API_BASE_URL}/purchase-orders"
    )

    # Chuyển JSON response thành dữ liệu Python
    purchase_orders = response.json()

    # Hiển thị danh sách PO
    st.dataframe(purchase_orders)


    # --------------------------------------------------------
    # 8.2. Tạo danh sách Purchase Order ID
    # --------------------------------------------------------

    # Ví dụ:
    #
    # purchase_orders =
    # [
    #     {"purchase_order_id": 1, ...},
    #     {"purchase_order_id": 2, ...}
    # ]
    #
    # purchase_order_ids sẽ thành:
    # [1, 2]

    purchase_order_ids = [
        po["purchase_order_id"]
        for po in purchase_orders
    ]


    # --------------------------------------------------------
    # 8.3. Create Purchase Order - Full Form
    # --------------------------------------------------------

    st.subheader("Create Purchase Order")

    # Lấy danh sách Supplier
    supplier_response = requests.get(
        f"{API_BASE_URL}/suppliers"
    )
    suppliers = supplier_response.json()

    # Lấy danh sách Product
    product_response = requests.get(
        f"{API_BASE_URL}/products"
    )
    products = product_response.json()


    # Tạo dictionary:
    # supplier_name -> supplier_id
    supplier_options = {
        supplier["supplier_name"]: supplier["supplier_id"]
        for supplier in suppliers
    }

    # Tạo dictionary:
    # product_name -> product_id
    product_options = {
        product["product_name"]: product["product_id"]
        for product in products
    }


    # Chỉ hiển thị form nếu đã có Supplier và Product
    if supplier_options and product_options:

        # ----------------------------------------------------
        # Chọn Supplier
        # ----------------------------------------------------

        selected_supplier_name = st.selectbox(
            "Supplier",
            list(supplier_options.keys()),
            key="create_po_supplier"
        )


        # ----------------------------------------------------
        # Chọn trạng thái ban đầu
        # ----------------------------------------------------

        status = st.selectbox(
            "Status",
            [
                "DRAFT",
                "CONFIRMED"
            ],
            key="create_po_status"
        )


        # ----------------------------------------------------
        # Chọn Product
        # ----------------------------------------------------

        selected_product_name = st.selectbox(
            "Product",
            list(product_options.keys()),
            key="create_po_product"
        )


        # ----------------------------------------------------
        # Nhập Quantity
        # ----------------------------------------------------

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1,
            key="create_po_quantity"
        )


        # ----------------------------------------------------
        # Nhập Purchase Price
        # ----------------------------------------------------

        purchase_price = st.number_input(
            "Purchase Price",
            min_value=1,
            step=100000,
            key="create_po_purchase_price"
        )


        # ----------------------------------------------------
        # Create Purchase Order
        # ----------------------------------------------------

        if st.button("Create Purchase Order"):

            # =================================================
            # BƯỚC 1: TẠO PURCHASE ORDER
            # =================================================

            # Lấy supplier_id từ Supplier đã chọn
            selected_supplier_id = supplier_options[
                selected_supplier_name
            ]

            # Chuẩn bị dữ liệu tạo PO
            po_payload = {
                "supplier_id": selected_supplier_id,
                "status": status
            }

            # Gửi request tạo Purchase Order
            po_response = requests.post(
                f"{API_BASE_URL}/purchase-orders",
                json=po_payload
            )


            # =================================================
            # BƯỚC 2: NẾU TẠO PO THÀNH CÔNG
            # =================================================

            if po_response.status_code == 200:

                # Đọc response backend
                po_result = po_response.json()

                # Lấy ID của PO vừa được tạo
                purchase_order_id = po_result[
                    "purchase_order_id"
                ]


                # =================================================
                # BƯỚC 3: THÊM PRODUCT VÀO PO VỪA TẠO
                # =================================================

                # Lấy product_id
                selected_product_id = product_options[
                    selected_product_name
                ]

                # Chuẩn bị dữ liệu item
                item_payload = {
                    "product_id": selected_product_id,
                    "quantity": quantity,
                    "purchase_price": purchase_price
                }

                # Gửi request thêm Product vào PO
                item_response = requests.post(
                    f"{API_BASE_URL}/purchase-orders/"
                    f"{purchase_order_id}/items",
                    json=item_payload
                )


                # =================================================
                # BƯỚC 4: KIỂM TRA KẾT QUẢ
                # =================================================

                if item_response.status_code == 200:

                    st.success(
                        f"Purchase Order #{purchase_order_id} "
                        f"created successfully"
                    )

                else:

                    st.error(
                        "Purchase Order was created, "
                        "but Product could not be added"
                    )


            else:

                st.error(
                    "Failed to create Purchase Order"
                )


    else:

        st.info(
            "Create at least one Supplier and Product first"
        )

        # --------------------------------------------------------
    # 8.4. View Purchase Order Detail
    # --------------------------------------------------------

    st.subheader("Purchase Order Detail")

    if purchase_order_ids:

        selected_purchase_order_id = st.selectbox(
            "Select Purchase Order",
            purchase_order_ids,
            key="po_detail_select"
        )

        if st.button("View Purchase Order Detail"):

            response = requests.get(
                f"{API_BASE_URL}/purchase-orders/"
                f"{selected_purchase_order_id}"
            )

            purchase_order_detail = response.json()

            st.dataframe(purchase_order_detail)

    else:
        st.info("No Purchase Orders available")


    # --------------------------------------------------------
    # 8.5. Update Purchase Order Status
    # --------------------------------------------------------

    st.subheader("Update Purchase Order Status")

    if purchase_order_ids:

        # Chọn PO cần cập nhật
        selected_po_for_status = st.selectbox(
            "Purchase Order",
            purchase_order_ids,
            key="po_status_select"
        )

        # Chọn trạng thái mới
        new_status = st.selectbox(
            "New Status",
            [
                "CONFIRMED",
                "RECEIVED",
                "CANCELLED"
            ],
            key="po_status_value"
        )

        # Bấm nút cập nhật
        if st.button("Update Purchase Order Status"):

            payload = {
                "status": new_status
            }

            response = requests.put(
                f"{API_BASE_URL}/purchase-orders/"
                f"{selected_po_for_status}/status",
                json=payload
            )

            result = response.json()

            # Business rule backend từ chối chuyển trạng thái
            if result.get("message") == "Invalid status transition":

                st.error(
                    f"Invalid transition: "
                    f"{result.get('current_status')} → "
                    f"{result.get('requested_status')}"
                )

            elif response.status_code == 200:

                st.success(
                    "Purchase Order status updated successfully"
                )

            else:

                st.error(
                    "Failed to update Purchase Order status"
                )

    else:
        st.info("No Purchase Orders available")