# Database Setup

Run the scripts in this order from MySQL:

```sql
SOURCE database/schema.sql;
SOURCE database/sample_data.sql;
```

The schema is normalized into roles, users, employees, and audit logs. Users reference roles through `role_id`; audit logs reference users through `user_id`; employees remain independent domain records so employee lifecycle data is not coupled to authentication accounts.
