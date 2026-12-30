## **5.8 Migration Process**

### **1\. Data Extraction**

The historical data was extracted from an Excel containing multiple sheets corresponding to different years. The workbook was loaded using Pandas, allowing all sheets to be processed.

### **2\. Data Cleaning and Standardization**

The data from each sheet was cleaned and standardized to ensure consistency between the different historical records. Column names were standardized, missing values were handled, duplicate records were removed, and values such as customer names, emails, flavors, fillings, referrals, and statuses were normalized.

### **3\. Handling Missing Historical Data**

Because some records are historical and certain information can no longer be recovered, missing values were handled according to the database requirements. Information such as unavailable email addresses and order dates was stored as `NULL` rather than assigning fabricated values. Invalid or missing values in `persons` were standardized to `1`.

### **4\. Customer Identification**

Customers were checked before insertion into the database. When a customer already existed, a new customer record was not created. Instead, the existing `customer_id` was retrieved and associated with the corresponding order.

For historical records without an email address, the customer's name was used together with the absence of an email to identify an existing customer.

### **5\. Product Identification**

Products were checked using their `flavor` and `fillings`. If the product already existed, its existing `product_id` was reused. Otherwise, a new product was created.

### **6\. Status Standardization**

The original status values were converted into numerical identifiers corresponding to the `status` table:

* `PENDIENTE` → `1`  
* `ENTREGADO` → `2`  
* `DONADO` → `2`  
* `TRUEQUE` → `2`  
* `CANCELADO` → `3`

Records marked as `DUPLICADO` were removed before the migration because they are duplicated.

### **7\. Order Creation**

After obtaining the required foreign keys (`customer_id`, `product_id`, and `status_id`), each historical record was converted into an order and inserted into the `orders` table.

### **8\. Database Loading**

The cleaned and transformed records were inserted into PostgreSQL using SQLAlchemy and a database session. Transactions were committed after the migration was successfully processed.

### **9\. Data Integrity Validation**

Finally, the migrated data was validated by checking foreign-key relationships, primary-key uniqueness, required fields, duplicate records, and the consistency of the migrated information.