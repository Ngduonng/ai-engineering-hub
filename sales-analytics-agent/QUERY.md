# Hướng dẫn từng bước

Hướng dẫn từng bước cách kết nối MongoDB và HubSpot trong MindsDB, thực hiện truy vấn chéo giữa hai nguồn và sử dụng AI agent trên chính dữ liệu đó.

---

## 1. Tạo Cơ sở dữ liệu

Kết nối MongoDB (đánh giá sản phẩm, doanh số bán hàng) và HubSpot (công ty, liên hệ) làm nguồn dữ liệu (datasource) cho MindsDB.

**MongoDB**

```sql
CREATE DATABASE mongodb_data
WITH ENGINE = 'mongodb',
PARAMETERS = {
    "host": "mongodb+srv://demouser:MindsDB_demo@mindsdb-demo.whljnvh.mongodb.net/demo"
};
```

**HubSpot**

```sql
CREATE DATABASE hubspot_data
WITH ENGINE = 'hubspot',
PARAMETERS = {
    "access_token": "pat-na1-d7a93c10-07d1-45fd-ac7a-b109d00d9e2b"
};
```

---

## 2. Hiển thị dữ liệu

Kiểm tra dữ liệu từ từng nguồn.

**Các công ty trên HubSpot** (các trường mẫu):

```sql
SELECT name, domain, industry, annualrevenue, numberofemployees
FROM hubspot_data.companies
LIMIT 10;
```

**Đánh giá trên MongoDB** (các trường mẫu):

```sql
SELECT customer_email, product_sku, star_rating, review_title, review_text
FROM mongodb_data.reviews
LIMIT 10;
```

---

## 3. Truy vấn dữ liệu

### Truy vấn trên một cơ sở dữ liệu

**Câu hỏi: Điểm đánh giá sản phẩm trung bình là bao nhiêu?**

```sql
SELECT AVG(star_rating) AS average_rating
FROM mongodb_data.reviews;
```

### Truy vấn chéo giữa nhiều cơ sở dữ liệu

**Câu hỏi: Top 10 khách hàng hàng đầu theo doanh thu là những ai?**

```sql
SELECT
    hc.firstname,
    hc.lastname,
    ROUND(SUM(ps.sales_amount), 2) AS total_revenue
FROM mongodb_data.product_sales AS ps
JOIN hubspot_data.contacts AS hc ON ps.customer_email = hc.email
GROUP BY hc.firstname, hc.lastname
ORDER BY total_revenue DESC
LIMIT 10;
```

---

## 4. Tạo Agent

Định nghĩa một `sales_agent` có khả năng trả lời các câu hỏi trên dữ liệu liên hệ HubSpot và doanh số sản phẩm MongoDB.

```sql
CREATE AGENT sales_agent
USING
    model = {
        "provider": "openai",
        "model_name": "gpt-5.4",
        "api_key": "<your-openai-api-key>"
    },
    data = {
        "tables": [
            "hubspot_data.contacts",
            "mongodb_data.product_sales"
        ]
    },
    prompt_template = '
        hubspot_data.contacts stores CRM contact data including:
        id, email, firstname, lastname, jobtitle, company, city,
        website, lifecyclestage, hs_lead_status.

        mongodb_data.product_sales stores sales order line items including:
        order_number, order_date, customer_email, city, state, product_sku,
        sales_quantity, discount_percent, sales_price, sales_amount,
        sales_tax_percent, tax_amount.

        To join both sources, use:
        hubspot_data.contacts.email = mongodb_data.product_sales.customer_email.
    ',
    timeout = 60;
```

---

## 5. Truy vấn Agent

### Câu hỏi trên một cơ sở dữ liệu

```sql
SELECT answer FROM sales_agent
WHERE question = 'What is the total revenue in product sales?';
```

### Câu hỏi chéo nhiều cơ sở dữ liệu

```sql
SELECT answer FROM sales_agent
WHERE question = 'What is the lifecycle stage of noah.johnson@clearwaterholdings.co, and how much have they spent in total?';
```
