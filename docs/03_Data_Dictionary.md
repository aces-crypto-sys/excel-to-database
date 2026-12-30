# **Data Dictionary**

## **5.1 Source File Information**

| Field | Data Type | Required | Example | Description |
| ----- | ----- | ----- | ----- | ----- |
| File name | VARCHAR | Yes | VENTAS\_likeadream\_Original | Original Excel file  |
| File Format  | VARCHAR  | Yes  | .xlsx  | Source file format  |
| Number of Sheets  | INT  | Yes  | 9 | Total worksheets |
| Source | VARCHAR  | Yes  | Company Sales Department  | Origin of the dataset  |
| Encoding  | VARCHAR  | No  | UTF-8  | Character encoding if applicable  |
| Last Modified  | DATE  | No  | 06-08-2021 | Last modification date  |

## **5.2 Excel Dataset Columns**

| Field | Data Type | Required | Nullable | Description |
| ----- | ----- | ----- | ----- | ----- |
| FECHA | DATE | Yes | No | Transaction date |
| CLIENTE | VARCHAR | Yes | Yes | Customer name |
| CONCEPTO | VARCHAR | Yes | Yes | Sales description |
| MONTO | DECIMAL(10,2) | Yes | No | Transaction amount |
| NUMERO DE PEDIDO | INT | Yes | No | Unique order identifier |
| RECOMENDADA | VARCHAR | No | Yes | Recommendation source or referring customer |
| SABOR | VARCHAR | No | Yes | Product flavor selected by the customer |
| RELLENOS | VARCHAR | No | Yes | Filling(s) selected for the product |
| PERSONAS | INT | No | Yes | Estimated number of people the product serves |
| STATUS | ENUM | Yes | No | Current order status (e.g., Pending, Completed, Cancelled) |

## 

## **5.3 Data Quality Assessment**

| Field | Data Type | Description |
| ----- | ----- | ----- |
| Missing Values  | INT | Total number of missing values detected across the dataset.  |
| Duplicate Rows  | INT | Number of duplicate records identified and removed.  |
| Invalid Dates  | INT | Number of records containing invalid or unrecognized date formats.  |
| Empty Flavor Names  | INT | Number of records with missing or blank values in the **SABOR** and **RELLENOS** fields.  |
| Empty Number of persons | INT | Number of records with missing or invalid values in the **PERSONAS** field.  |
| Empty referrals | INT | Number of records with missing values in the **RECOMENDADA** field.  |

## **5.4 Data Cleaning Operations**

| Operation | Description |
| ----- | ----- |
| Remove Duplicate Records  | Removed duplicate rows to ensure data uniqueness.  |
| Standardize Date Format  | Converted all dates to his preferred day format `DD-MM-YYYY (Mexico)`.  |
| Validate Dates  | Replaced invalid date values with `NULL` or corrected them when possible.  |
| Remove Unnamed Columns  | Deleted automatically generated Excel columns (`Unnamed: 0`).  |
| Trim Whitespace  | Removed leading and trailing spaces from column names and text values.  |
| Standardize Column Names  | Renamed columns using a consistent naming convention.  |
| Handle Missing Values  | Identified and processed missing values according to business rules.  |
| Standardize Text Values  | Normalized text formatting (capitalization, spacing, spelling when applicable).  |
| Validate Numeric Fields  | Ensured numeric columns such as **MONTO** and **PERSONAS** contained valid numeric values.  |
| Export Clean Dataset  | Saved the cleaned dataset in Excel format for SQL database migration.  |

## **5.5 SQL Database Tables**

| Table Name | Description |
| ----- | ----- |
| customers | Stores customer information migrated from the cleaned Excel dataset.  |
| products | Stores product information, including flavor, fillings, and referrals, migrated from the cleaned Excel dataset.  |
| orders | Stores sales order transactions, including order details, dates, amounts, and status, migrated from the cleaned Excel dataset.  |
| status | Stores information about the current status of the order |
| users | Srores the users that are going to use the application and its hashed passwords |

## 

## 

## **5.6 Database Fields**

| Table Name | Field | Data Type | Primary Key | Foreign Key | Nullable | Description |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| **customers** | `customer_id` | SERIAL | Yes | No | No | Unique identifier for each customer. |
| **customers** | `customer_name` | VARCHAR(100) | No | No | No | Customer's full name. |
| **customers** | `email` | VARCHAR(50) | No | No | **Yes** | Customer's email address. Historical records may not contain an email because this information was not collected or can no longer be recovered. |
| **products** | `product_id` | SERIAL | Yes | No | No | Unique identifier for each product. |
| **products** | `flavor` | VARCHAR(100) | No | No | No | Product flavor. |
| **products** | `fillings` | VARCHAR(255) | No | No | **Yes** | Product filling. Some historical records do not contain filling information. |
| **status** | `status_id` | SERIAL | Yes | No | No | Unique identifier for each order status. |
| **status** | `status_name` | VARCHAR(20) | No | No | No | Name of the order status. |
| **orders** | `order_id` | SERIAL | Yes | No | No | Unique identifier for each order. |
| **orders** | `order_date` | DATE | No | No | **Yes** | Date on which the order was placed. Some historical records have missing or unrecoverable dates. |
| **orders** | `amount` | DECIMAL(10,2) | No | No | No | Total order amount. |
| **orders** | `recommended_by` | VARCHAR(100) | No | No | **Yes** | Person or source who referred the customer. Historical records may not contain referral information. |
| **orders** | `persons` | INT | No | No | No | Number of people the order serves. When the historical record contained no valid numerical value, it was standardized to 1 during data cleaning. |
| **orders** | `customer_id` | INT | No | **Yes** | No | References the customer who placed the order. |
| **orders** | `product_id` | INT | No | **Yes** | No | References the product associated with the order. |
| **orders** | `status_id` | INT | No | **Yes** | No | References the status associated with the order. |
| **users** | `user_id` | INT | Yes | **No** | No | References the id associated with the user |
| **users** | `user_name` | VARCHAR(50) | No | **No** | No | Unique username used by the employee to identify themselves when logging into the system.  |
| **users** | `password_hash` | VARCHAR(100) | No | **No** | No | Securely hashed representation of the employee's password, used to authenticate the user without storing the original password.  |

**Handling of Missing Historical Data:**  
The database allows `NULL` values in selected fields as a consequence of the historical nature of the records. Some information, such as customer email addresses, order dates, product fillings, and referral information, was not recorded in the original historical data or can no longer be reliably recovered. Rather than introducing fabricated or potentially misleading values, these fields are stored as `NULL` when the information is unavailable. This approach preserves the integrity of the original records while clearly distinguishing missing information from valid data. 

## **5.7 Migration Log \# Pending**

| Field | Data Type | Description |
| ----- | ----- | ----- |
| `email` | VARCHAR(50) | Historical records without a recoverable email address were converted to `NULL` instead of using `"Unknown"`, since the original information cannot be reliably recovered. |
| `order_date` | DATE | Missing or invalid historical dates were converted to `NULL` because the original date cannot be reliably recovered. |
| `fillings` | VARCHAR(255) | Missing filling information was standardized as `NULL` when no reliable historical value was available. |
| `persons` | INT | Missing, invalid, or non-numeric values were standardized to `1` to satisfy the database constraint requiring a positive number of persons. |
| `status_id` | INT | Status values were standardized into numerical foreign keys: `PENDIENTE = 1`, `ENTREGADO/DONADO/TRUEQUE = 2`, and `CANCELADO = 3`. |

## **Historical Data Considerations:**

## **During the migration, several records contained incomplete or invalid information due to the historical nature of the dataset. When missing information could not be reliably recovered, the corresponding database field was assigned `NULL` rather than an arbitrary value. Other fields, such as `persons`, were standardized according to the database's business rules to maintain data integrity and satisfy database constraints. Duplicate records were also removed before migration to prevent redundant entries.** 

## **5.8 Validation Rules**

| Field | Validation Rule | Error Message |
| ----- | ----- | ----- |
| order\_iD | Must be unique and not null. | Duplicate or missing Order ID. |
| customer\_name | Cannot be empty. | Customer name is required. |
| order\_date | Dates must match the client's preferred day format (DD-MM-YYYY). | Invalid date format. |
| amount | Must be greater than or equal to 0\. | Amount cannot be negative. |
| persons | Must be a positive integer. | Invalid number of persons. |
| status | Must be one of: Pending, Completed, Cancelled. | Invalid order status. |
| flavor | Cannot exceed 100 characters. | Flavor name is too long. |
| fillings | Cannot exceed 255 characters. | Fillings description is too long. |
| concept | Cannot exceed 100 characters. | The Concept of the product is too long |

## 

## **5.9 Reports**

| Report Name | Description |
| ----- | ----- |
| Orders Report | Displays all migrated orders. |
| Customer Report | Lists all customers stored in the database. |
| Product Report | Lists all products stored in the database. |

## **5.10 Data Types**

| Data Type | Description |
| ----- | ----- |
| VARCHAR | Stores variable-length text strings.  |
| INT | Stores whole numbers.  |
| FLOAT | Stores approximate decimal numbers.  |
| DECIMAL | Stores fixed-precision decimal values, typically for monetary amounts.  |
| DATE | Stores calendar dates in the preferred day format of the client (DD-MM-YYYY).  |
| DATETIME | Stores both date and time values.  |
| BOOLEAN | Stores logical values (TRUE or FALSE).  |

