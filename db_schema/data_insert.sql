USE luxury_car_rental;

-- Populate roles
INSERT INTO roles (role_name) VALUES
('admin'),
('manager'),
('customer');

-- Populate document types
INSERT INTO document (doc_name, doc_number) VALUES
('Dowód osobisty', 'ABC123456'),
('Paszport', 'EA5543219'),
('Dowód osobisty', 'XYZ987654'),
('Paszport', 'EB1234567'),
('Dowód osobisty', 'DEF456789'),
('ID Card', 'GBR789012'),
('Passport', 'US123456789'),
('ID Card', 'DE987654321'),
('Passport', 'FR456789123'),
('ID Card', 'IT789123456'),
('Passport', 'ES321654987'),
('ID Card', 'NL456789123'),
('Passport', 'SE789123456'),
('ID Card', 'DK123456789'),
('Passport', 'NO987654321');

-- Populate users (with international names and details)
INSERT INTO user (first_name, last_name, email, phone_number, password_hash, created_at, roles_role_id, pesel_no, document_doc_id) VALUES
('Jan', 'Kowalski', 'jan.kowalski@email.pl', '+48501234567', SHA2('password123', 256), '2023-01-01 10:00:00', 3, '82010112345', 1),
('Anna', 'Nowak', 'anna.nowak@email.pl', '+48602345678', SHA2('password456', 256), '2023-01-02 11:00:00', 3, '90020223456', 2),
('Piotr', 'Wiśniewski', 'piotr.wisniewski@email.pl', '+48703456789', SHA2('password789', 256), '2023-01-03 12:00:00', 3, '85030334567', 3),
('Magdalena', 'Wójcik', 'magdalena.wojcik@email.pl', '+48804567890', SHA2('passwordabc', 256), '2023-01-04 13:00:00', 2, '88040445678', 4),
('Adam', 'Kowalczyk', 'adam.kowalczyk@email.pl', '+48905678901', SHA2('passworddef', 256), '2023-01-05 14:00:00', 1, '87050556789', 5),
('John', 'Smith', 'john.smith@email.com', '+447123456789', SHA2('ukpass123', 256), '2023-02-01 10:00:00', 3, '76060667890', 6),
('Emma', 'Johnson', 'emma.j@email.com', '+447234567890', SHA2('ukpass456', 256), '2023-02-02 11:00:00', 3, '79070778901', 7),
('Hans', 'Schmidt', 'hans.schmidt@email.de', '+491234567890', SHA2('depass123', 256), '2023-02-03 12:00:00', 3, '81080889012', 8),
('Marie', 'Dubois', 'marie.dubois@email.fr', '+33123456789', SHA2('frpass123', 256), '2023-02-04 13:00:00', 3, '83090990123', 9),
('Giuseppe', 'Rossi', 'g.rossi@email.it', '+391234567890', SHA2('itpass123', 256), '2023-02-05 14:00:00', 3, '85101001234', 10),
('Carlos', 'Garcia', 'c.garcia@email.es', '+34123456789', SHA2('espass123', 256), '2023-02-06 15:00:00', 3, '87111112345', 11),
('Lars', 'Andersen', 'l.andersen@email.dk', '+4512345678', SHA2('dkpass123', 256), '2023-02-07 16:00:00', 3, '89121223456', 12),
('Sofia', 'Andersson', 's.andersson@email.se', '+46123456789', SHA2('sepass123', 256), '2023-02-08 17:00:00', 3, '91131334567', 13),
('Erik', 'Nielsen', 'e.nielsen@email.dk', '+4523456789', SHA2('dkpass456', 256), '2023-02-09 18:00:00', 3, '93141445678', 14),
('Oliver', 'Hansen', 'o.hansen@email.no', '+4712345678', SHA2('nopass123', 256), '2023-02-10 19:00:00', 3, '95151556789', 15);

-- Populate car brands (luxury brands)
INSERT INTO car_brands (brand_name) VALUES
('Mercedes-Benz'),
('BMW'),
('Audi'),
('Porsche'),
('Lexus'),
('Jaguar'),
('Land Rover'),
('Bentley'),
('Maserati'),
('Ferrari');

-- Populate car models
INSERT INTO model (model_name, car_brands_brand_id) VALUES
('S-Class', 1),
('7 Series', 2),
('A8', 3),
('Panamera', 4),
('LS', 5),
('F-PACE', 6),
('Range Rover', 7),
('Continental GT', 8),
('Quattroporte', 9),
('F8 Tributo', 10),
('G-Class', 1),
('AMG GT', 1),
('X7', 2),
('M8 Gran Coupe', 2),
('RS Q8', 3),
('RS e-tron GT', 3),
('Cayenne', 4),
('911 GT3', 4),
('RX', 5),
('LC 500', 5),
('I-PACE', 6),
('XJ', 6),
('Defender', 7),
('Range Rover Sport', 7),
('Flying Spur', 8),
('Bentayga', 8),
('Levante', 9),
('MC20', 9),
('SF90 Stradale', 10),
('812 Superfast', 10);

-- Populate car types
INSERT INTO car_types (type_name) VALUES
('Sedan'),
('SUV'),
('Sports Car'),
('Coupe'),
('Convertible');

-- Populate fuel types
INSERT INTO fuel_types (fuel_name) VALUES
('Petrol'),
('Diesel'),
('Hybrid'),
('Electric'),
('Plug-in Hybrid');

-- Populate car status
INSERT INTO car_status (status_name) VALUES
('Available'),
('Rented'),
('Maintenance'),
('Reserved'),
('Out of Service');

-- Populate branches in major Polish cities
INSERT INTO branch (branch_name, location, phone_number) VALUES
('Warsaw Downtown', 'ul. Nowy Świat 1, 00-001 Warszawa', '+48221234567'),
('Kraków Old Town', 'Rynek Główny 1, 31-042 Kraków', '+48121234567'),
('Gdańsk Marina', 'ul. Długa 1, 80-001 Gdańsk', '+48581234567'),
('Wrocław Centrum', 'ul. Świdnicka 1, 50-001 Wrocław', '+48711234567'),
('Poznań Business', 'ul. Półwiejska 1, 61-001 Poznań', '+48611234567');

-- Populate city
INSERT INTO city (city_name, branch_branch_id) VALUES
('Warszawa', 1),
('Kraków', 2),
('Gdańsk', 3),
('Wrocław', 4),
('Poznań', 5);

-- Populate cars (with realistic Polish market prices)
INSERT INTO car (year, seats, daily_rate, car_types_type_id, car_brands_brand_id, fuel_types_fuel_id, car_status_status_id, branch_branch_id, model_model_id, image_url)
VALUES
(2023, 5, 2500.00, 1, 1, 3, 1, 1, 1, 'https://gcb.vd.onl/clients/20053/images/6782915F-9CC7-885A-7934-78787FD3B890/HS/4/W1K6G6DB5RA289135_330.jpg'),  -- Mercedes S-Class
(2023, 5, 2200.00, 1, 2, 1, 1, 1, 2, 'https://www.bmwusa.com/content/dam/bmw/common/vehicles/2024/my25/7-series/core-model/desktop/BMW-MY25-7Series-DetailPage-FiveThings-04-Desktop.jpg.bmwimg.xlarge.jpg'),    -- BMW 7 Series
(2023, 5, 2300.00, 1, 3, 2, 1, 2, 3, 'https://uploads.audi-mediacenter.com/system/production/media/106752/images/f7f5fc4907a3576fda61c8f90ff2236dd6df610f/A218485_web_1440.jpg?1698489249'),    -- Audi A8
(2023, 4, 3000.00, 1, 4, 1, 1, 2, 4, 'https://images-porsche.imgix.net/-/media/EF493E3F2EFA4639AD7DC8100544D4E6_317C931650634732AB704E99B3BC39E9_PA24P5DOX0001-panamera-rear?w=900&q=85&crop=faces%2Centropy%2Cedges&auto=format'), -- Porsche Panamera
(2023, 5, 2100.00, 1, 5, 3, 1, 3, 5, 'https://tmna.aemassets.toyota.com/is/image/toyota/lexus/images/models/ls/2024/gallery/Lexus-LS-gallery-12-thumbnail-desktop-1440x811-LEX-LSG-MY24-0060.jpg?wid=1440&hei=811'), -- Lexus LS
(2023, 5, 3500.00, 2, 1, 1, 1, 1, 11, 'https://www.mbusa.com/content/dam/mb-nafta/us/myco/my25/g-class/byo-options/2025-AMG-G-SUV-MP-012.jpg'),
(2023, 4, 4000.00, 3, 1, 1, 1, 2, 12, 'https://images.squarespace-cdn.com/content/v1/5f886b8b92e5ff15710df969/1714475222601-MCD6VCNVMI5YRSD1LS3B/mercedes-amg-gt-63-se-performance-garcarek2.jpg'),
(2023, 7, 2800.00, 2, 2, 1, 1, 3, 13, 'https://www.bmwusa.com/content/dam/bmw/common/vehicles/2025/my26/x-models/x7/bmw-m/desktop/BMW-MY26-X7-MPerformance-Features-03-Desktop.jpg.bmwimg.xlarge.jpg'),
(2023, 4, 3800.00, 3, 2, 1, 1, 4, 14, 'https://www.bmw.pl/content/dam/bmw/common/all-models/m-series/m8-coupe/2022/onepager/bmw-m8-coupe-onepager-mc-highlights-m8-coupe-hero-desktop.jpg/jcr:content/renditions/cq5dam.resized.img.1680.large.time1637862161063.jpg'),
(2023, 5, 3200.00, 2, 3, 1, 1, 5, 15, 'https://media.audi.com/is/image/audi/nemo/models/q8/rs-q8/my-2025/stage-large-image/RSQ8_2024_6653-L.jpg?width=1920'),
(2023, 4, 3000.00, 1, 3, 4, 1, 1, 16, 'https://media.audi.com/is/image/audi/nemo/models/audi-e-tron-gt/rs-e-tron-gt/my-2025/feature-gallery/RSeGT_2024_6552-L.jpg?width=1920'),
(2023, 5, 3600.00, 2, 4, 1, 1, 2, 17, 'https://images-porsche.imgix.net/-/media/22E47AA0F1B5481585FCD2975B71A6E5_C544CDAF0F114393B7C146289EB271DB_CY24J5SOX0004-cayenne-turbo-gt-side?w=2560&h=1440&q=45&crop=faces%2Centropy%2Cedges&auto=format'),
(2023, 2, 4500.00, 3, 4, 1, 1, 3, 18, 'https://images-porsche.imgix.net/-/media/D41AD8E7D55E45BDA5CFE8651F497A74_145CD2F719DF4CC88352C7DC0B71C560_CZ23V20OX0038-911-gt3-rs-side?w=1500&q=85&crop=faces%2Centropy%2Cedges&auto=format'),
(2023, 5, 2400.00, 2, 5, 3, 1, 4, 19, 'https://tmna.aemassets.toyota.com/is/image/toyota/lexus/images/models/rx/2025/gallery/Lexus-RX-Gallery-Desktop-1440x811-LEX-RXF-MY23-0025.jpg?wid=1440&hei=811'),
(2023, 4, 2800.00, 5, 5, 1, 1, 5, 20, 'https://tmna.aemassets.toyota.com/is/image/toyota/lexus/images/models/lc/2024/gallery/Lexus-LC-gallery-desktop-1440x811-LEX-LC5-MY24-0043.jpg?wid=1440&hei=811'),
(2023, 5, 2600.00, 2, 6, 4, 1, 1, 21, 'https://www.autocentrum.pl/ODRmLmpwYCUzDzpeXwxtMXBXbkIRFGIiOwEpQhMWPWkkCD4eGRgha2cMLVxBRnZ0MVp4D0NCfHRmVHsMSU97InwHPApSCg'),
(2023, 5, 2700.00, 1, 6, 1, 1, 2, 22, 'https://www.autocentrum.pl/NzgyLmpwYRsGGzpeXwxsD0VDbkIRFGMcDhUpQhMWPFcRHD4eGRggVVIYfwlCFixNBE54D0NCfxgESX4OQEB2SEkTPApSCg'),
(2023, 5, 2900.00, 2, 7, 1, 1, 3, 23, 'https://www.topgear.com/sites/default/files/2021/07/DEF_110_V8_ONROAD_210721_11.jpg?w=892&h=502'),
(2023, 5, 3800.00, 2, 7, 5, 1, 4, 24, 'https://media.cdn-jaguarlandrover.com/api/v2/images/76823/w/1600/h/900.jpg'),
(2023, 5, 4200.00, 1, 8, 1, 1, 5, 25, 'https://www.bentleymotors.com/content/dam/bm/websites/bmcom/bentleymotors-com/about-bentley/bentley-story/flying-spur/CFS%202005.jpg/_jcr_content/renditions/original.image_file.976.549.file/CFS%202005.jpg');

-- Populate rental status
INSERT INTO rental_status (status_name) VALUES
('Active'),
('Completed'),
('Cancelled'),
('Overdue'),
('Reserved');

-- Populate payment method
INSERT INTO payment_method (method_name) VALUES
('Credit Card'),
('Debit Card'),
('Bank Transfer'),
('Cash'),
('Digital Wallet');

-- Populate payment status
INSERT INTO payment_status (status_name) VALUES
('Pending'),
('Completed'),
('Failed'),
('Refunded'),
('Partially Paid');

-- Insert sample rentals and payments
INSERT INTO rental (start_date, end_date, total_cost, rental_status_status_id, user_user_id, car_car_id, rental_period)
VALUES
('2024-01-01', '2024-01-05', 10000.00, 2, 1, 1, 4),  -- Completed rental
('2024-02-01', '2024-02-07', 15400.00, 1, 2, 2, 6),  -- Active rental
('2024-02-15', '2024-02-20', 11500.00, 4, 3, 3, 5),  -- Overdue rental
('2024-03-01', NULL, 6000.00, 5, 4, 4, 3),           -- Reserved rental
('2024-03-15', NULL, 8400.00, 3, 5, 5, 4);           -- Cancelled rental

-- Insert corresponding payments
INSERT INTO payment (amount, payment_date, payment_method_method_id, paymnet_status_status_id, rental_rental_id)
VALUES
(10000.00, '2024-01-01 10:00:00', 1, 2, 1),  -- Completed payment
(15400.00, '2024-02-01 11:00:00', 2, 1, 2),  -- Pending payment
(5750.00, '2024-02-15 12:00:00', 3, 5, 3),   -- Partially paid
(2000.00, '2024-03-01 13:00:00', 1, 1, 4),   -- Deposit for reservation
(8400.00, '2024-03-15 14:00:00', 4, 4, 5);   -- Refunded payment

-- Add more rentals
INSERT INTO rental (start_date, end_date, total_cost, rental_status_status_id, user_user_id, car_car_id, rental_period)
VALUES
-- Additional rentals
('2024-01-10', '2024-01-15', 17500.00, 2, 6, 6, 5),
('2024-01-20', '2024-01-25', 20000.00, 2, 7, 7, 5),
('2024-02-05', '2024-02-10', 14000.00, 2, 8, 8, 5),
('2024-02-12', '2024-02-18', 22800.00, 1, 9, 9, 6),
('2024-02-25', '2024-03-02', 22400.00, 1, 10, 10, 7),
('2024-03-05', '2024-03-10', 15000.00, 1, 11, 11, 5),
('2024-03-08', '2024-03-12', 18000.00, 1, 12, 12, 4),
('2024-03-10', '2024-03-17', 20300.00, 5, 13, 13, 7),
('2024-03-12', '2024-03-16', 16800.00, 5, 14, 14, 4),
('2024-03-15', '2024-03-20', 21000.00, 5, 15, 15, 5);

-- Add more payments
INSERT INTO payment (amount, payment_date, payment_method_method_id, paymnet_status_status_id, rental_rental_id)
VALUES
-- Additional payments
(17500.00, '2024-01-10 10:00:00', 1, 2, 6),
(20000.00, '2024-01-20 11:00:00', 2, 2, 7),
(14000.00, '2024-02-05 12:00:00', 3, 2, 8),
(22800.00, '2024-02-12 13:00:00', 1, 1, 9),
(22400.00, '2024-02-25 14:00:00', 2, 1, 10),
(15000.00, '2024-03-05 15:00:00', 3, 1, 11),
(18000.00, '2024-03-08 16:00:00', 4, 1, 12),
(5000.00, '2024-03-10 17:00:00', 1, 1, 13),
(4000.00, '2024-03-12 18:00:00', 2, 1, 14),
(6000.00, '2024-03-15 19:00:00', 3, 1, 15); 