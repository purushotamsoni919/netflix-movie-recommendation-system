-- SQL Schema for Netflix Content & Recommender Analytics
CREATE DATABASE IF NOT EXISTS netflix_db;
USE netflix_db;

DROP TABLE IF EXISTS netflix_catalog;

CREATE TABLE netflix_catalog (
    show_id VARCHAR(20) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    genre VARCHAR(100) NOT NULL,
    director VARCHAR(100) NOT NULL,
    release_year INT NOT NULL,
    user_rating DECIMAL(3, 1) NOT NULL,
    duration_min INT NOT NULL
);

CREATE INDEX idx_genre ON netflix_catalog(genre);
CREATE INDEX idx_rating ON netflix_catalog(user_rating);
