--Getting column_name and data_type
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name= 'online_retail';

--selecting the distinct of the customerid 
SELECT DISTINCT(customerid)
FROM online_retail;
