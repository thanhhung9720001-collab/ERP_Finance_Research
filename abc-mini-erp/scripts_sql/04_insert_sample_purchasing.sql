INSERT INTO purchase_orders (
    supplier_id,
    order_date,
    status
)
VALUES
    (1, CURRENT_TIMESTAMP, 'CONFIRMED'),
    (2, CURRENT_TIMESTAMP, 'DRAFT');


INSERT INTO purchase_order_items (
    purchase_order_id,
    product_id,
    quantity,
    purchase_price
)
VALUES
    (1, 1, 2, 15000000),
    (1, 2, 3, 14000000),
    (2, 3, 1, 16500000);