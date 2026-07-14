# CRM AI HCP ER Diagram

users
------
id (PK)
first_name
last_name
email
password_hash
role
is_active
created_at
updated_at

        |
        | 1
        |
        | N

interactions
------------
id (PK)
user_id (FK)
hcp_id (FK)
interaction_type
notes
ai_summary
sentiment
follow_up_date
created_at
updated_at

        |
        | N
        |
        | N

interaction_products
--------------------
interaction_id (FK)
product_id (FK)

products
---------
id (PK)
product_name
category
description
created_at
updated_at

hcps
----
id (PK)
doctor_name
specialty
hospital
city
state
phone
email
created_at
updated_at