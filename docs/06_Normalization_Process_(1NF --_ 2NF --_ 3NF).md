# **Normalization Process (1NF → 2NF → 3NF)**

## **6.1 First Normal Form (1NF)**

**Objective**

Ensure that every column contains atomic values and each record is uniquely identified.

**Actions**

* Removed repeating groups.  
* Ensured atomic values.  
* Added a primary key (`order_id`).

## **6.2 Second Normal Form (2NF)**

**Objective**

Separate entities to eliminate partial dependencies.

**Actions**

* Created the customers table.  
* Created the products table.  
* Linked orders using foreign keys.

## **6.3 Third Normal Form (3NF)**

**Objective**

Remove transitive dependencies and improve consistency.

**Actions**

* Customer information is stored only in customers.  
* Product information is stored only in products.  
* Order information remains in orders.  
* Foreign keys enforce relationships between tables.