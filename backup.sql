--
-- PostgreSQL database dump
--

\restrict dqbFiQGwuUIsa8B1y2kMTHz57fZx2yfX0fBshjvKReEWGfqF3ZgTBHGe0fXNe0n

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_categorie; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, ordine_meniu) VALUES (1, 'Tricouri', 'Tricouri pentru femei, bărbați și copii, pentru purtat zilnic sau la sport.', 'albastru', 'fa-solid fa-shirt', 1);
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, ordine_meniu) VALUES (2, 'Pantaloni', 'Blugi, pantaloni de stofă și pantaloni de trening.', 'gri', 'fa-solid fa-person', 2);
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, ordine_meniu) VALUES (3, 'Geci', 'Geci și jachete pentru toamnă și iarnă.', 'maro', 'fa-solid fa-vest', 3);
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, ordine_meniu) VALUES (4, 'Rochii', 'Rochii de zi și de seară.', 'roșu', 'fa-solid fa-person-dress', 4);
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, ordine_meniu) VALUES (5, 'Hanorace', 'Hanorace și bluze groase pentru sezonul rece.', 'verde', 'fa-solid fa-snowflake', 5);


--
-- Name: aplicatie_vestimentara_categorie_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_categorie_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict dqbFiQGwuUIsa8B1y2kMTHz57fZx2yfX0fBshjvKReEWGfqF3ZgTBHGe0fXNe0n

--
-- PostgreSQL database dump
--

\restrict 7ZLN7q9mYYY88pcF9gwXQKKWomong4RHRdfOY7OWgQt8aZROtQci1lMuzDE2Uoq

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_brand; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (1, 'Zara', 'Spania', 1975, 'https://www.zara.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (2, 'H&M', 'Suedia', 1947, 'https://www.hm.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (3, 'Nike', 'SUA', 1964, 'https://www.nike.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (4, 'Levi''s', 'SUA', 1853, 'https://www.levi.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (5, 'Patagonia', 'SUA', 1973, 'https://www.patagonia.com');


--
-- Name: aplicatie_vestimentara_brand_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_brand_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 7ZLN7q9mYYY88pcF9gwXQKKWomong4RHRdfOY7OWgQt8aZROtQci1lMuzDE2Uoq

--
-- PostgreSQL database dump
--

\restrict 9XoMsTvpYdMsPgdlRtlJcXVaumjaAciRJIlc6wBET6tPRrQIl4Gmm8jbvmk1FO1

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_colectie; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_colectie (id, nume, sezon, data_lansare, editie_limitata) VALUES (1, 'Primăvară 2026', 'primavara', '2026-03-01', false);
INSERT INTO django.aplicatie_vestimentara_colectie (id, nume, sezon, data_lansare, editie_limitata) VALUES (2, 'Vară 2026', 'vara', '2026-06-01', false);
INSERT INTO django.aplicatie_vestimentara_colectie (id, nume, sezon, data_lansare, editie_limitata) VALUES (3, 'Toamnă 2026', 'toamna', '2026-09-01', false);
INSERT INTO django.aplicatie_vestimentara_colectie (id, nume, sezon, data_lansare, editie_limitata) VALUES (4, 'Iarnă 2026', 'iarna', '2026-12-01', false);
INSERT INTO django.aplicatie_vestimentara_colectie (id, nume, sezon, data_lansare, editie_limitata) VALUES (5, 'Capsula Eco 2026', 'toamna', '2026-10-15', true);


--
-- Name: aplicatie_vestimentara_colectie_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_colectie_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 9XoMsTvpYdMsPgdlRtlJcXVaumjaAciRJIlc6wBET6tPRrQIl4Gmm8jbvmk1FO1

--
-- PostgreSQL database dump
--

\restrict RAVui8HLUsdyZnLmqJVGT9cncHQ8XnoGpKz8d5Zil9cmTOQpgVPpOfAiFlV3Fcf

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_magazin; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_magazin (id, nume, adresa, oras, telefon, data_deschidere, suprafata_mp) VALUES (1, 'Magazin Militari', 'Bd. Iuliu Maniu nr. 7', 'București', '0722 345 678', '2018-03-15', 250);
INSERT INTO django.aplicatie_vestimentara_magazin (id, nume, adresa, oras, telefon, data_deschidere, suprafata_mp) VALUES (2, 'Magazin Unirii', 'Bd. Unirii nr. 15', 'București', '0722 345 679', '2019-09-01', 180.5);
INSERT INTO django.aplicatie_vestimentara_magazin (id, nume, adresa, oras, telefon, data_deschidere, suprafata_mp) VALUES (3, 'Magazin Cluj', 'Str. Memorandumului nr. 20', 'Cluj-Napoca', '0744 123 456', '2021-04-10', 210);
INSERT INTO django.aplicatie_vestimentara_magazin (id, nume, adresa, oras, telefon, data_deschidere, suprafata_mp) VALUES (4, 'Magazin Iași', 'Bd. Ștefan cel Mare nr. 8', 'Iași', '0755 987 654', '2022-05-20', 160);
INSERT INTO django.aplicatie_vestimentara_magazin (id, nume, adresa, oras, telefon, data_deschidere, suprafata_mp) VALUES (5, 'Magazin Brașov', 'Str. Republicii nr. 30', 'Brașov', '0766 222 333', '2024-02-01', 140);


--
-- Name: aplicatie_vestimentara_magazin_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_magazin_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict RAVui8HLUsdyZnLmqJVGT9cncHQ8XnoGpKz8d5Zil9cmTOQpgVPpOfAiFlV3Fcf

--
-- PostgreSQL database dump
--

\restrict U8zJkwAtC1aVepNK78w3Ht0ckxkZbGQrue8viYLeqTh1geBemJrBNsSahdEqtC1

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_ambalaj; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_ambalaj (id, nume, culoare, nivel_rezistenta, descriere) VALUES (1, 'a', 'b', 5, 'bleeh');
INSERT INTO django.aplicatie_vestimentara_ambalaj (id, nume, culoare, nivel_rezistenta, descriere) VALUES (2, 'creion', 'verde', 2, 'un creion verde marca bic');
INSERT INTO django.aplicatie_vestimentara_ambalaj (id, nume, culoare, nivel_rezistenta, descriere) VALUES (3, 'Caiet Studentesc', 'portocaliu', 5, 'Caiet studentesc cu 50 file veline');
INSERT INTO django.aplicatie_vestimentara_ambalaj (id, nume, culoare, nivel_rezistenta, descriere) VALUES (4, 'Pungă de hârtie', 'maro', 3, 'Pungă din hârtie reciclată pentru produse ușoare.');
INSERT INTO django.aplicatie_vestimentara_ambalaj (id, nume, culoare, nivel_rezistenta, descriere) VALUES (5, 'Cutie de carton', 'alb', 7, 'Cutie pentru comenzile online.');


--
-- Name: aplicatie_vestimentara_ambalaj_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_ambalaj_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict U8zJkwAtC1aVepNK78w3Ht0ckxkZbGQrue8viYLeqTh1geBemJrBNsSahdEqtC1

--
-- PostgreSQL database dump
--

\restrict RutkMYQxWMFi1xC1j6LUZFvkjydd8Eqhw50kDCE4nkdVY6fo34aweELh0fFUxKi

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_raion; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_raion (id, nr_raion, denumire, etaj, magazin_id) VALUES (1, 1, 'Femei', 0, 1);
INSERT INTO django.aplicatie_vestimentara_raion (id, nr_raion, denumire, etaj, magazin_id) VALUES (2, 2, 'Bărbați', 0, 1);
INSERT INTO django.aplicatie_vestimentara_raion (id, nr_raion, denumire, etaj, magazin_id) VALUES (3, 3, 'Copii', 1, 1);
INSERT INTO django.aplicatie_vestimentara_raion (id, nr_raion, denumire, etaj, magazin_id) VALUES (4, 1, 'Femei', 0, 2);
INSERT INTO django.aplicatie_vestimentara_raion (id, nr_raion, denumire, etaj, magazin_id) VALUES (5, 2, 'Bărbați', 1, 2);


--
-- Name: aplicatie_vestimentara_raion_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_raion_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict RutkMYQxWMFi1xC1j6LUZFvkjydd8Eqhw50kDCE4nkdVY6fo34aweELh0fFUxKi

--
-- PostgreSQL database dump
--

\restrict r9mLXM7pVjXS6TR7HZseSR99fa8XtqakhLlkdCVkMojqSwlLfDG1g2nFRghb4Im

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_produs; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (1, 'Tricou basic alb', 'Tricou din bumbac cu croială dreaptă, potrivit pentru purtat zilnic.', 49.99, 'unisex', 'bumbac', 'alb', '2026-12-10 15:29:29.419119+02', '{XS,S,M,L,XL}', 40, false, 2, 1, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (2, 'Tricou sport Dri-FIT', 'Tricou ușor care elimină transpirația, pentru antrenamente.', 129.99, 'barbati', 'poliester', 'negru', '2026-12-10 15:30:13.52574+02', '{S,M,L,XL,XXL}', 25, false, 3, 1, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (4, 'Blugi 501 Original', 'Blugi clasici cu croială dreaptă și nasturi.', 449, 'barbati', 'denim', 'albastru', '2026-12-10 15:32:19.454161+02', '{S,M,L,XL}', 20, false, 4, 2, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (3, 'Tricou din bumbac organic', 'Tricou din bumbac organic certificat, vopsit fără substanțe toxice.', 149, 'femei', 'bumbac organic', 'verde', '2026-12-10 15:31:31.505965+02', '{XS,S,M,L}', 15, true, 5, 1, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (5, 'Blugi mom fit', 'Blugi cu talie înaltă și croială lejeră.', 199.99, 'femei', 'denim', 'albastru', '2026-12-10 15:33:21.616407+02', '{XS,S,M,L}', 18, false, 1, 2, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (6, 'Pantaloni de trening', 'Pantaloni moi din bumbac, cu elastic în talie.', 99.99, 'copii', 'bumbac', 'gri', '2026-12-10 15:34:02.411462+02', '{XS,S,M}', 30, false, 2, 2, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (7, 'Geacă de puf', 'Geacă matlasată, caldă, cu glugă detașabilă.', 599.99, 'femei', 'nailon și puf', 'negru', '2026-12-10 15:34:45.253579+02', '{S,M,L,XL}', 10, false, 1, 3, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (8, 'Geacă din fleece reciclat', 'Geacă din fleece obținut din sticle de plastic reciclate.', 699, 'unisex', 'fleece reciclat', 'bej', '2026-12-10 15:35:32.809371+02', '{S,M,L,XL}', 8, true, 5, 3, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (9, 'Rochie midi florală', 'Rochie lejeră cu imprimeu floral, lungime midi.', 259.99, 'femei', 'vâscoză', 'roșu', '2026-12-10 15:36:11.870856+02', '{XS,S,M,L}', 12, false, 1, 4, NULL);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, gen, material, culoare, data_adaugare, marimi_disponibile, stoc, produs_eco, brand_id, categorie_id, imagine) VALUES (10, 'Hanorac cu glugă', 'Hanorac din bumbac pufos pe interior, cu buzunar în față.', 249.99, 'unisex', 'bumbac', 'gri', '2026-12-10 15:36:53.969669+02', '{S,M,L,XL}', 22, false, 3, 5, NULL);


--
-- Name: aplicatie_vestimentara_produs_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_produs_id_seq', 11, true);


--
-- PostgreSQL database dump complete
--

\unrestrict r9mLXM7pVjXS6TR7HZseSR99fa8XtqakhLlkdCVkMojqSwlLfDG1g2nFRghb4Im

--
-- PostgreSQL database dump
--

\restrict nGJs26hjeJ3Sce3sLXxzFzes1sn6nFm8buZRyx1yhgLQTuym8neZI5pFGpJDOch

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_produs_colectii; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (1, 1, 2);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (2, 2, 2);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (3, 3, 1);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (4, 3, 5);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (5, 4, 3);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (6, 5, 1);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (7, 6, 3);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (8, 7, 4);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (9, 8, 3);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (10, 8, 5);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (11, 9, 2);
INSERT INTO django.aplicatie_vestimentara_produs_colectii (id, produs_id, colectie_id) VALUES (12, 10, 3);


--
-- Name: aplicatie_vestimentara_produs_colectii_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_produs_colectii_id_seq', 13, true);


--
-- PostgreSQL database dump complete
--

\unrestrict nGJs26hjeJ3Sce3sLXxzFzes1sn6nFm8buZRyx1yhgLQTuym8neZI5pFGpJDOch

--
-- PostgreSQL database dump
--

\restrict tSc5vxBYVT09YM1Viu7RX2jyuMhdaWYxpXgycw2cYHOlcyfszJKwtGuyaWCXFoI

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_eveniment; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_eveniment (id, nume, tip, data_inceput, data_sfarsit, reducere_procent, online, magazin_id) VALUES (1, 'Black Friday 2026', 'reducere', '2026-11-27', '2026-11-30', 40, true, NULL);
INSERT INTO django.aplicatie_vestimentara_eveniment (id, nume, tip, data_inceput, data_sfarsit, reducere_procent, online, magazin_id) VALUES (2, 'Lansarea colecției Iarnă 2026', 'lansare', '2026-12-01', '2026-12-03', 0, false, 1);
INSERT INTO django.aplicatie_vestimentara_eveniment (id, nume, tip, data_inceput, data_sfarsit, reducere_procent, online, magazin_id) VALUES (3, 'Prezentare de modă - Primăvară 2026', 'prezentare', '2026-03-14', '2026-03-14', 0, false, 2);
INSERT INTO django.aplicatie_vestimentara_eveniment (id, nume, tip, data_inceput, data_sfarsit, reducere_procent, online, magazin_id) VALUES (4, 'Reduceri de vară', 'reducere', '2026-07-15', '2026-08-15', 25, false, 3);
INSERT INTO django.aplicatie_vestimentara_eveniment (id, nume, tip, data_inceput, data_sfarsit, reducere_procent, online, magazin_id) VALUES (5, 'Lansarea Capsulei Eco', 'lansare', '2026-10-15', '2026-10-20', 10, true, NULL);


--
-- Name: aplicatie_vestimentara_eveniment_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_eveniment_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict tSc5vxBYVT09YM1Viu7RX2jyuMhdaWYxpXgycw2cYHOlcyfszJKwtGuyaWCXFoI

--
-- PostgreSQL database dump
--

\restrict RO2ujH4ffqbBPUAG7UT8ddareH2KBlvJPrsvvy33iIrrhEj8NbyAoD3iaVQaCyH

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_eveniment_produse; Type: TABLE DATA; Schema: django; Owner: useradminvscode1
--

INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (1, 1, 1);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (2, 1, 5);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (3, 1, 9);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (4, 1, 7);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (5, 2, 10);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (6, 2, 7);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (7, 3, 9);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (8, 3, 3);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (9, 3, 5);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (10, 4, 9);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (11, 4, 2);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (12, 5, 8);
INSERT INTO django.aplicatie_vestimentara_eveniment_produse (id, eveniment_id, produs_id) VALUES (13, 5, 3);


--
-- Name: aplicatie_vestimentara_eveniment_produse_id_seq; Type: SEQUENCE SET; Schema: django; Owner: useradminvscode1
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_eveniment_produse_id_seq', 13, true);


--
-- PostgreSQL database dump complete
--

\unrestrict RO2ujH4ffqbBPUAG7UT8ddareH2KBlvJPrsvvy33iIrrhEj8NbyAoD3iaVQaCyH

