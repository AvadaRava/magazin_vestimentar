@ECHO OFF

IF EXIST backup.sql DEL backup.sql
SET PGPASSWORD=puchinita

ECHO Realizam procesarea tabelelor

(FOR %%t IN ("aplicatie_vestimentara_categorie" "aplicatie_vestimentara_brand" "aplicatie_vestimentara_colectie" "aplicatie_vestimentara_magazin" "aplicatie_vestimentara_ambalaj" "aplicatie_vestimentara_raion" "aplicatie_vestimentara_produs" "aplicatie_vestimentara_produs_colectii" "aplicatie_vestimentara_eveniment" "aplicatie_vestimentara_eveniment_produse") DO (
    ECHO Tabelul %%t

    "C:\Program Files\PostgreSQL\18\bin\pg_dump.exe" --column-inserts --data-only --inserts -h localhost -U useradminvscode1 -p 5432 --schema django -d magazin_vestimentar -t %%t >> backup.sql
))

SET PGPASSWORD=