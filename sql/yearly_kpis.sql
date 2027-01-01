SELECT year,
       SUM(sales)                                   AS sales,
       ROUND(SUM(total_aed) / 1e9, 1)               AS value_aed_bn,
       ROUND(SUM(total_aed) * 1.0 / SUM(sales))     AS avg_ticket_aed,
       ROUND(100.0 * SUM(CASE WHEN sale_type = 'Off-plan' THEN sales ELSE 0 END) / SUM(sales), 1) AS offplan_share_pct,
       ROUND(100.0 * SUM(CASE WHEN property_type = 'villa' THEN sales ELSE 0 END) / SUM(sales), 1) AS villa_share_pct,
       ROUND(SUM(median_aed_per_sqft * sales) * 1.0 / SUM(sales)) AS wtd_median_psf
FROM sales
GROUP BY year
ORDER BY year;
