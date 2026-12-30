## **5.9 Testing & Validation**

The migrated database was tested and validated to ensure that the data was transferred correctly from the original Excel files to PostgreSQL and that the database constraints and relationships were maintained.

| Test | Validation Method | Expected Result |
| ----- | ----- | ----- |
| Record count | Compare the number of valid Excel records with the number of records inserted into PostgreSQL. | The number of migrated records should match the number of valid records after cleaning. |
| Duplicate customers | Check for duplicate customer records using the available customer identification criteria. | Existing customers should not be inserted more than once. |
| Duplicate products | Check `flavor` and `fillings` combinations in the `products` table. | The same product should not be unnecessarily duplicated. |
| Foreign keys | Verify `customer_id`, `product_id`, and `status_id` in `orders`. | Every foreign key should reference an existing record. |
| Status validation | Check the values in `orders.status_id` against the `status` table. | Every order should have a valid status. |
| NULL validation | Check fields where historical information was unavailable. | `NULL` should only appear in fields where the original information could not be recovered. |
| Persons validation | Check the `persons` column. | All values should be greater than 0\. |
| Amount validation | Check the `amount` column. | All order amounts should be greater than or equal to 0\. |
| Date validation | Check `order_date` values. | Valid historical dates should be stored as `DATE`; unrecoverable dates should be `NULL`. |
| Database constraints | Test primary keys, foreign keys, `NOT NULL`, and `CHECK` constraints. | Invalid records should be rejected by PostgreSQL. |
| Migration execution | Execute the migration script multiple times or against a controlled dataset. | The migration should complete without unexpected database errors. |

### **Final Validation**

> After the migration, SQL queries were used to verify the integrity and consistency of the resulting database. The validation focused on record counts, primary and foreign keys, duplicate records, missing historical information, status relationships, and database constraints. The results confirmed that the cleaned Excel data was successfully transformed into the relational structure defined in PostgreSQL.

