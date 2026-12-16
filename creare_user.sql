CREATE USER useradminvscode1 WITH ENCRYPTED PASSWORD 'parola';
GRANT ALL ON DATABASE magazin_vestimentar TO useradminvscode1;
ALTER ROLE useradminvscode1 SET search_path = django, public;
GRANT ALL ON SCHEMA django to useradminvscode1;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA django TO useradminvscode1;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA django TO useradminvscode1;
GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA django TO useradminvscode1;