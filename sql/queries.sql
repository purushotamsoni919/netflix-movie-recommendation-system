-- Production Analytical SQL Queries for Netflix Content Analytics

-- Query 1: Top Rated Genres Overview
SELECT 
    genre,
    COUNT(*) AS title_count,
    ROUND(AVG(user_rating), 2) AS avg_user_rating,
    ROUND(AVG(duration_min), 0) AS avg_duration_mins
FROM netflix_catalog
GROUP BY genre
ORDER BY avg_user_rating DESC;

-- Query 2: Director Portfolio & Rating Benchmark
SELECT 
    director,
    COUNT(*) AS movies_directed,
    ROUND(AVG(user_rating), 2) AS director_avg_rating
FROM netflix_catalog
GROUP BY director
HAVING movies_directed >= 10
ORDER BY director_avg_rating DESC;
