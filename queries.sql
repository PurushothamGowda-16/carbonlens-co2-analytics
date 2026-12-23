-- name: yearly_total
SELECT year, SUM(co2) AS co2, SUM(population) AS population
FROM emissions GROUP BY year ORDER BY year;

-- name: top_emitters
SELECT country, co2,
       ROUND(100.0 * co2 / SUM(co2) OVER (), 2) AS share_pct
FROM emissions WHERE year = (SELECT MAX(year) FROM emissions)
ORDER BY co2 DESC LIMIT 10;

-- name: fastest_growth
WITH y AS (SELECT MAX(year) AS last FROM emissions)
SELECT n.country, o.co2 AS co2_before, n.co2 AS co2_now,
       ROUND(100.0 * (n.co2 - o.co2) / o.co2, 1) AS growth_pct
FROM emissions n
JOIN y ON n.year = y.last
JOIN emissions o ON o.country = n.country AND o.year = y.last - 10
WHERE n.co2 >= 100
ORDER BY growth_pct DESC LIMIT 10;

-- name: per_capita_leaders
SELECT country, co2_per_capita FROM emissions
WHERE year = (SELECT MAX(year) FROM emissions) AND population > 5000000
ORDER BY co2_per_capita DESC LIMIT 10;
