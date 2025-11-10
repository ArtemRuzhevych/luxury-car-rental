CREATE DATABASE luxury_car_rental;

USE luxury_car_rental;

CREATE TABLE branch 
    ( 
     branch_id    SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     branch_name  VARCHAR (255)  NOT NULL , 
     location     VARCHAR (255)  NOT NULL , 
     phone_number VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE car 
    ( 
     car_id               SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     year                 DECIMAL (4)  NOT NULL , 
     seats                SMALLINT  NOT NULL , 
     daily_rate           DECIMAL (10,2)  NOT NULL , 
     car_types_type_id    SMALLINT  NOT NULL , 
     car_brands_brand_id  SMALLINT , 
     fuel_types_fuel_id   SMALLINT  NOT NULL , 
     car_status_status_id SMALLINT  NOT NULL , 
     branch_branch_id     SMALLINT , 
     model_model_id       SMALLINT  NOT NULL ,
     image_url            VARCHAR(255)
    ) 
;

CREATE TABLE car_brands 
    ( 
     brand_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     brand_name VARCHAR (100)  NOT NULL 
    ) 
;

CREATE TABLE car_status 
    ( 
     status_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     status_name VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE car_types 
    ( 
     type_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     type_name VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE city 
    ( 
     city_name        VARCHAR (60)  NOT NULL , 
     branch_branch_id SMALLINT 
    ) 
;

CREATE TABLE document 
    ( 
     doc_id     SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     doc_name   VARCHAR (30)  NOT NULL , 
     doc_number VARCHAR (60)  NOT NULL 
    ) 
;

CREATE TABLE fuel_types 
    ( 
     fuel_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     fuel_name VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE model 
    ( 
     model_id            SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     model_name          VARCHAR (30)  NOT NULL , 
     car_brands_brand_id SMALLINT  NOT NULL 
    ) 
;

CREATE TABLE payment 
    ( 
     payment_id               SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     amount                   DECIMAL (10,2)  NOT NULL , 
     payment_date             TIMESTAMP (0)  NOT NULL , 
     payment_method_method_id SMALLINT  NOT NULL , 
     paymnet_status_status_id SMALLINT  NOT NULL , 
     rental_rental_id         SMALLINT  NOT NULL 
    ) 
;

CREATE TABLE payment_method 
    ( 
     method_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     method_name VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE payment_status 
    ( 
     status_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     status_name VARCHAR (60) NOT NULL 
    ) 
;

CREATE TABLE rental 
    ( 
     rental_id               SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     start_date              DATE  NOT NULL , 
     end_date                DATE , 
     total_cost              DECIMAL (10,2)  NOT NULL , 
     rental_status_status_id SMALLINT  NOT NULL , 
     user_user_id            SMALLINT  NOT NULL , 
     car_car_id              SMALLINT  NOT NULL , 
     rental_period           SMALLINT  NOT NULL 
    ) 
;

CREATE TABLE rental_status 
    ( 
     status_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     status_name VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE roles 
    ( 
     role_id   SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     role_name VARCHAR (20)  NOT NULL 
    ) 
;

CREATE TABLE user 
    ( 
     user_id         SMALLINT  NOT NULL AUTO_INCREMENT PRIMARY KEY, 
     first_name      VARCHAR (60)  NOT NULL , 
     last_name       VARCHAR (60)  NOT NULL , 
     email           VARCHAR (255)  NOT NULL , 
     phone_number    VARCHAR (20)  NOT NULL , 
     password_hash   VARCHAR (255)  NOT NULL , 
     created_at      TIMESTAMP  NOT NULL , 
     roles_role_id   SMALLINT  NOT NULL , 
     pesel_no        VARCHAR (11)  NOT NULL , 
     document_doc_id SMALLINT  NOT NULL 
    ) 
;

ALTER TABLE car 
    ADD CONSTRAINT car_branch_FK FOREIGN KEY 
    ( 
     branch_branch_id
    ) 
    REFERENCES branch 
    ( 
     branch_id
    ) 
;

ALTER TABLE car 
    ADD CONSTRAINT car_car_status_FK FOREIGN KEY 
    ( 
     car_status_status_id
    ) 
    REFERENCES car_status 
    ( 
     status_id
    ) 
;

ALTER TABLE car 
    ADD CONSTRAINT car_car_types_FK FOREIGN KEY 
    ( 
     car_types_type_id
    ) 
    REFERENCES car_types 
    ( 
     type_id
    ) 
;

ALTER TABLE car 
    ADD CONSTRAINT car_fuel_types_FK FOREIGN KEY 
    ( 
     fuel_types_fuel_id
    ) 
    REFERENCES fuel_types 
    ( 
     fuel_id
    ) 
;

ALTER TABLE car 
    ADD CONSTRAINT car_model_FK FOREIGN KEY 
    ( 
     model_model_id
    ) 
    REFERENCES model 
    ( 
     model_id
    ) 
;

ALTER TABLE city 
    ADD CONSTRAINT city_branch_FK FOREIGN KEY 
    ( 
     branch_branch_id
    ) 
    REFERENCES branch 
    ( 
     branch_id
    ) 
;

ALTER TABLE model 
    ADD CONSTRAINT model_car_brands_FK FOREIGN KEY 
    ( 
     car_brands_brand_id
    ) 
    REFERENCES car_brands 
    ( 
     brand_id
    ) 
;

ALTER TABLE payment 
    ADD CONSTRAINT payment_payment_method_FK FOREIGN KEY 
    ( 
     payment_method_method_id
    ) 
    REFERENCES payment_method 
    ( 
     method_id
    ) 
;

ALTER TABLE payment 
    ADD CONSTRAINT payment_paymnet_status_FK FOREIGN KEY 
    ( 
     paymnet_status_status_id
    ) 
    REFERENCES payment_status 
    ( 
     status_id
    ) 
;

ALTER TABLE payment 
    ADD CONSTRAINT payment_rental_FK FOREIGN KEY 
    ( 
     rental_rental_id
    ) 
    REFERENCES rental 
    ( 
     rental_id
    ) 
;

ALTER TABLE rental 
    ADD CONSTRAINT rental_car_FK FOREIGN KEY 
    ( 
     car_car_id
    ) 
    REFERENCES car 
    ( 
     car_id
    ) 
;

ALTER TABLE rental 
    ADD CONSTRAINT rental_rental_status_FK FOREIGN KEY 
    ( 
     rental_status_status_id
    ) 
    REFERENCES rental_status 
    ( 
     status_id
    ) 
;

ALTER TABLE rental 
    ADD CONSTRAINT rental_user_FK FOREIGN KEY 
    ( 
     user_user_id
    ) 
    REFERENCES user 
    ( 
     user_id
    ) 
;

ALTER TABLE user 
    ADD CONSTRAINT user_document_FK FOREIGN KEY 
    ( 
     document_doc_id
    ) 
    REFERENCES document 
    ( 
     doc_id
    ) 
;

ALTER TABLE user 
    ADD CONSTRAINT user_roles_FK FOREIGN KEY 
    ( 
     roles_role_id
    ) 
    REFERENCES roles 
    ( 
     role_id
    ) 
;