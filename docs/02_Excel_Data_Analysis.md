**Excel Data Analysis**

**Version:**   
0.01  
**Date:**  
Wednesday, 29 of July of 2026  
**Developer:**  
Carlos Aceves Castro

**1\. Introduction**  
To commence the project we need to do an analysis of the data that is in the Excel Spreadsheet. In this way we can find inconsistencies in data, and how they may be treated.

**2\. Source File**  
[**VENTAS\_likeadream.xlsx**](https://drive.google.com/open?id=1vwlnkUGD9KuAmONymWHzP3AoIwlOXtDr&usp=drive_copy) 

**3\. Worksheets Overview**

| Worksheet | Rows | Columns | Main Purpose | Status |
| ----- | ----- | ----- | ----- | ----- |
| Vtas 2014 | 41 | 9 | Sales from 2014 | Analyzed |
| Vtas 2015 | 95 | 7 | Sales from 2015 | Analyzed |
| Vtas 2016 | 137 | 7 | Sales from 2016 | Analyzed |
| Vtas 2017 | 140 | 7 | Sales from 2017 | Analyzed |
| Vtas 2018 | 154 | 7 | Sales from 2018 | Analyzed |
| Vtas 2019 | 156 | 7 | Sales from 2019 | Analyzed |
| Vtas 2020 | 304 | 12 | Sales from 2020 | Analyzed |
| Vtas 2021 | 325 | 12 | Sales from 2021 | Analyzed |
| Recuperación de clientes | 99 | 8 | Contacted persons during pandemic | Analyzed |

**4\. Sheet Analysis**

**General information**

**Worksheet:** Vtas 2014

| Property | Value |
| ----- | ----- |
| Rows | 41 |
| Columns | 9 |
| Missing Values | 188 |
| Duplicate Rows | 3 |

**Worksheet:** Vtas 2015

| Property | Value |
| ----- | ----- |
| Rows | 95 |
| Columns | 7 |
| Missing Values | 188 |
| Duplicate Rows | 1 |

**Worksheet:** Vtas 2016

| Property | Value |
| ----- | ----- |
| Rows | 137 |
| **Columns** | **7** |
| Missing Values | 233 |
| Duplicate Rows | 1 |

**Worksheet:** Vtas 2017

| Property | Value |
| ----- | ----- |
| Rows | 140 |
| Columns | 7 |
| Missing Values | 273 |
| Duplicate Rows | 0 |

**Worksheet:** Vtas 2018

| Property | Value |
| ----- | ----- |
| Rows | 154 |
| Columns | 7 |
| Missing Values | 298 |
| Duplicate Rows | 0 |

**Worksheet:** Vtas 2019

| Property | Value |
| ----- | ----- |
| Rows | 156 |
| Columns | 11 |
| Missing Values | 923 |
| Duplicate Rows | 1 |

**Worksheet:** Vtas 2020

| Property | Value |
| ----- | ----- |
| Rows | 304 |
| Columns | 12 |
| Missing Values | 728 |
| Duplicate Rows | 0 |

**Worksheet:** Vtas 2021

| Property | Value |
| ----- | ----- |
| Rows | 325 |
| Columns | 12 |
| Missing Values | 1780 |
| Duplicate Rows | 117 |

**Worksheet:** RECUPERACIÓN DE CLIENTES

| Property | Value |
| ----- | ----- |
| Rows | 99 |
| Columns | 8 |
| Missing Values | 473 |
| Duplicate Rows | 0 |

**Columns**

**Worksheet:** Vtas 2014

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| CONCEPTO | object | 6 | Product sold |
| CLIENTE | object | 5 | Customer name |
| FECHA | datetime\[ns\] | 6 | Sale date |
| MONTO | float64 | 5 | Sale amount |
| VENTA POR MES | float64 | 41 | Calculated field |
| VENTA TOTAL | float64 | 6 | Calculated field |
| Unnamed: 6 | object | 38 | Explanation why it did not cost to the client |
| Unnamed: 7 | float64 | 41 | Not defined |
| Unnamed: 8 | object | 40 | Not defined |

**Worksheet:** Vtas 2015

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| CONCEPTO | object | 3 | Product sold |
| CLIENTE | object | 3 | Customer name |
| FECHA | datetime\[ns\] | 2 | Sale date |
| MONTO | float64 | 3 | Sale amount |
| VENTA POR MES | float64 | 82 | Calculated field |
| VENTA TOTAL | float64 | 3 | Calculated field |
| Unnamed: 6 | object | 92 | Explanation why it did not cost to the client |

## **Worksheet:** VTAS 2016

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| CONCEPTO | object | 3 | Product sold |
| CLIENTE | object | 2 | Customer name |
| FECHA | object | 3 | Sale date (should be converted to datetime) |
| MONTO | float64 | 2 | Sale amount |
| VENTA POR MES | float64 | 125 | Calculated monthly sales |
| VENTA TOTAL | float64 | 3 | Calculated total sales |
| Unnamed: 6 | object | 135 | Explanation or additional comments |

## **Worksheet:** VTAS 2017

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| CONCEPTO | object | 2 | Product sold |
| CLIENTE | object | 1 | Customer name |
| FECHA | object | 2 | Sale date (should be converted to datetime) |
| MONTO | float64 | 1 | Sale amount |
| VENTA POR MES | float64 | 128 | Calculated monthly sales |
| VENTA TOTAL | float64 | 2 | Calculated total sales |
| Unnamed: 6 | object | 137 | Explanation or additional comments |

## **Worksheet:** VTAS 2018

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| CONCEPTO | object | 2 | Product sold |
| CLIENTE | object | 1 | Customer name |
| FECHA | object | 2 | Sale date (should be converted to datetime) |
| MONTO | float64 | 1 | Sale amount |
| VENTA POR MES | float64 | 142 | Calculated monthly sales |
| VENTA TOTAL | float64 | 2 | Calculated total sales |
| Unnamed: 6 | object | 148 | Explanation or additional comments |

## **Worksheet:** VTAS 2019

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| CONCEPTO | object | 3 | Product sold |
| CLIENTE | object | 3 | Customer name |
| FECHA | object | 2 | Sale date (should be converted to datetime) |
| MONTO | float64 | 3 | Sale amount |
| VENTA POR MES | float64 | 143 | Calculated monthly sales |
| VENTA TOTAL | float64 | 3 | Calculated total sales |
| Unnamed: 6 | object | 150 | Additional comments |
| Unnamed: 7 | float64 | 156 | Empty/unused column |
| Unnamed: 8 | object | 155 | Empty/unused column |
| Unnamed: 9 | object | 152 | Empty/unused column |
| Unnamed: 10 | object | 153 | Empty/unused column |

## **Worksheet:** VTAS 2020

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| hor wheels | object | 49 | Category or promotional field (needs clarification) |
| CONCEPTO | object | 2 | Product sold |
| CLIENTE | object | 1 | Customer name |
| Unnamed: 3 | object | 89 | Empty/unused column |
| FECHA | datetime64\[ns\] | 1 | Sale date |
| SABOR | object | 103 | Product flavor |
| RELLENOS | object | 111 | Product filling |
| PERSONAS | object | 73 | Number of servings/people |
| MONTO | float64 | 2 | Sale amount |
| VENTA POR MES | float64 | 292 | Calculated monthly sales |
| VENTA TOTAL | float64 | 4 | Calculated total sales |
| STATUS | object | 1 | Order status |

## **Worksheet:** VTAS 2021

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| NUMERO DE PEDIDO | object | 118 | Order identifier |
| CONCEPTO | object | 120 | Product sold |
| CLIENTE | object | 118 | Customer name |
| RECOMENDADA | object | 126 | Recommendation source |
| FECHA | datetime 64\[ns\] | 120 | Sale date |
| SABOR | object | 168 | Product flavor |
| RELLENOS | object | 180 | Product filling |
| PERSONAS | object | 158 | Number of servings/people |
| MONTO | float64 | 118 | Sale amount |
| VENTA POR MES | object | 318 | Calculated monthly sales (stored as text) |
| VENTA TOTAL | float64 | 118 | Calculated total sales |
| STATUS | object | 118 | Order status |

## 

## 

## 

## **Worksheet:** RECUPERACIÓN DE CLIENTES

| Column | Data Type | Missing Values | Notes |
| ----- | ----- | ----- | ----- |
| Unnamed: 0 | float64 | 55 | Empty/auxiliary column |
| CLIENTE | object | 83 | Customer name |
| Unnamed: 2 | float64 | 99 | Empty/auxiliary column |
| Unnamed: 3 | int64 | 0 | Customer count or identifier |
| CLIENTE.1 | object | 7 | Customer name (second list) |
| Unnamed: 5 | float64 | 99 | Empty/auxiliary column |
| Unnamed: 6 | float64 | 65 | Empty/auxiliary column |
| CLIENTE.2 | object | 65 | Customer name (third list) |

**5\. Data Quality Assessment**  
The workbook contains sales records from 2016 to 2021 and a customer recovery sheet. Overall, the data is usable, but several quality issues were identified that should be addressed before loading the data into a relational database. 

## **Missing Values**

Several worksheets contain missing values in both required and calculated fields.

* Customer names (`CLIENTE`) are missing in multiple records.  
* Sale dates (`FECHA`) are incomplete.  
* Sale amounts (`MONTO`) have missing values.  
* Calculated fields such as **VENTA POR MES** and **VENTA TOTAL** contain many empty cells.  
* The 2021 worksheet contains a particularly high number of missing values across almost every column.

## **Data Type Consistency**

Data types are not consistent across worksheets.

Examples:

* `FECHA` is stored as **object** in 2016–2019 but as **datetime** in 2020–2021.  
* `VENTA POR MES` is **float64** in previous years but **object** in 2021\.  
* Some numeric columns may require conversion before analysis.

## **Unnecessary Columns**

Several worksheets include unnamed columns.

Examples:

* `Unnamed: 6`  
* `Unnamed: 7`  
* `Unnamed: 8`  
* `Unnamed: 9`  
* `Unnamed: 10`

These columns appear to be formatting artifacts or notes rather than actual business data.

## **Data Completeness**

The completeness of the data decreases over time.

* 2016–2019 contain relatively few missing values.  
* 2020 introduces new business attributes (Flavor, Fillings, Status).  
* 2021 has many incomplete records, suggesting partially entered orders or unused rows.

## **Consistency Between Worksheets**

The structure changes significantly across years.

Examples:

* New columns such as `SABOR`, `RELLENOS`, `PERSONAS`, `STATUS`, and `NUMERO DE PEDIDO` appear only in later years.  
* Earlier worksheets contain fewer attributes.  
* This indicates that the sales process evolved over time.

| Quality Aspect | Assessment |
| ----- | ----- |
| Missing Values | Moderate to High |
| Data Type Consistency | Moderate |
| Duplicate Columns | Low |
| Empty Columns | Moderate |
| Schema Consistency | Low |
| Overall Quality | Fair |

**7\. Conclusions**

The analysis of Excel shows that the sales data can be used to build a relational database; however, several data quality issues should be addressed first.

The main problems include missing values, inconsistent data types, multiple unnamed columns, and changes in the worksheet structure across different years. These issues may affect data integrity and analysis if they are not corrected.

Despite these problems, the file contains consistent business information such as customers, products, sales dates, and sale amounts, making it suitable for normalization and database design after proper cleaning.

The analysis also revealed that the data model evolved over time, with new attributes being added in later years (such as flavor, fillings, order status, and order number). Therefore, a unified and normalized database structure will improve consistency, reduce redundancy, and simplify future reporting.

**8\. Next Steps**

* Standardization of the data  
* Convert all date fields to a consistent `datetime` format.  
* Remove unnecessary and unnamed columns.  
* Handle missing values by correcting, imputing, or removing incomplete records.  
* Ensure consistent data types for each column.  
* Normalize the database (1NF, 2NF, and 3NF).  
* Design the relational database schema.  
* Create the physical database in PostgreSQL.  
* Import the cleaned data into the database.  
* Validate data integrity and test SQL queries.  
  