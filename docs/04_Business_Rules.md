**Business Rules**

| Rule ID | Business Rule | Justification |
| ----- | ----- | ----- |
| BR-001 | Every order must have a unique order number. | Prevents duplicate orders. |
| BR-002 | Every order must include a transaction date. | Required for sales tracking. |
| BR-003 | Every order must have a transaction amount greater than or equal to zero. | Prevents invalid sales values. |
| BR-004 | Every order must have a status. | Indicates the current stage of the order. |
| BR-005 | Customer names may be empty if the information was not provided. | Some historical records may not contain customer names. |
| BR-006 | Flavor information is optional. | Not all products require a flavor. |
| BR-007 | Filling information is optional. | Some products do not include fillings. |
| BR-008 | Referral information is optional. | Not every customer is referred by someone. |
| BR-009 | If the number of persons is provided, it must be greater than zero. | Prevents invalid values. |
| BR-010 | Order Status must be one the predefined values (Pending, Completed, Cancelled).  | Ensures consistent order tracking.  |

