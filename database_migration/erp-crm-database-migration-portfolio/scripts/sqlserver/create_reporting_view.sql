USE ERP_CRM;
GO

CREATE OR ALTER VIEW erp_crm.vw_order_details
AS
SELECT
    o.order_id,
    o.order_date,
    c.customer_id,
    c.name AS customer_name,
    c.city,
    c.email,
    p.product_id,
    p.product_name,
    p.price,
    o.quantity,
    (p.price * o.quantity) AS revenue
FROM erp_crm.orders AS o
INNER JOIN erp_crm.customers AS c
    ON o.customer_id = c.customer_id
INNER JOIN erp_crm.products AS p
    ON o.product_id = p.product_id;
GO
