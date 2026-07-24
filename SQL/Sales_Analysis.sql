USE sales_analytics;

-- 1. View the complete dataset
SELECT *
FROM sales;

-- 2. Total sales
SELECT SUM(Sales_Amount) AS Total_Sales
FROM sales;

-- 3. Total number of orders
SELECT COUNT(*) AS Total_Orders
FROM sales;

-- 4. Total quantity sold
SELECT SUM(Quantity_Sold) AS Total_Quantity_Sold
FROM sales;

-- 5. Average sales amount
SELECT AVG(Sales_Amount) AS Average_Sales
FROM sales;

-- 6. Highest sales amount
SELECT MAX(Sales_Amount) AS Highest_Sale
FROM sales;

-- 7. Lowest sales amount
SELECT MIN(Sales_Amount) AS Lowest_Sale
FROM sales;

-- 8. Total sales by region
SELECT Region,
       SUM(Sales_Amount) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 9. Total orders by region
SELECT Region,
       COUNT(*) AS Total_Orders
FROM sales
GROUP BY Region
ORDER BY Total_Orders DESC;

-- 10. Total quantity sold by region
SELECT Region,
       SUM(Quantity_Sold) AS Total_Quantity
FROM sales
GROUP BY Region
ORDER BY Total_Quantity DESC;

-- 11. Total sales by product category
SELECT Product_Category,
       SUM(Sales_Amount) AS Total_Sales
FROM sales
GROUP BY Product_Category
ORDER BY Total_Sales DESC;

-- 12. Total orders by product category
SELECT Product_Category,
       COUNT(*) AS Total_Orders
FROM sales
GROUP BY Product_Category
ORDER BY Total_Orders DESC;

-- 13. Average sales by product category
SELECT Product_Category,
       AVG(Sales_Amount) AS Average_Sales
FROM sales
GROUP BY Product_Category
ORDER BY Average_Sales DESC;

-- 14. Total sales by sales representative
SELECT Sales_Rep,
       SUM(Sales_Amount) AS Total_Sales
FROM sales
GROUP BY Sales_Rep
ORDER BY Total_Sales DESC;

-- 15. Total orders handled by each sales representative
SELECT Sales_Rep,
       COUNT(*) AS Total_Orders
FROM sales
GROUP BY Sales_Rep
ORDER BY Total_Orders DESC;

-- 16. Top 5 sales representatives
SELECT Sales_Rep,
       SUM(Sales_Amount) AS Total_Sales
FROM sales
GROUP BY Sales_Rep
ORDER BY Total_Sales DESC
LIMIT 5;

-- 17. Region and category-wise sales
SELECT Region,
       Product_Category,
       SUM(Sales_Amount) AS Total_Sales,
       COUNT(*) AS Total_Orders
FROM sales
GROUP BY Region, Product_Category
ORDER BY Region, Total_Sales DESC;

-- 18. North and South region sales
SELECT Region,
       Product_Category,
       SUM(Sales_Amount) AS Total_Sales
FROM sales
WHERE Region IN ('North', 'South')
GROUP BY Region, Product_Category
ORDER BY Total_Sales DESC;

-- 19. Electronics and Furniture sales
SELECT Region,
       Product_Category,
       SUM(Sales_Amount) AS Total_Sales,
       COUNT(*) AS Total_Orders
FROM sales
WHERE Product_Category IN ('Electronics', 'Furniture')
GROUP BY Region, Product_Category
ORDER BY Region, Total_Sales DESC;

-- 20. Categories with sales above 50000
SELECT Product_Category,
       SUM(Sales_Amount) AS Total_Sales
FROM sales
GROUP BY Product_Category
HAVING SUM(Sales_Amount) > 50000
ORDER BY Total_Sales DESC;

-- 21. Representatives with more than 10 orders
SELECT Sales_Rep,
       COUNT(*) AS Total_Orders
FROM sales
GROUP BY Sales_Rep
HAVING COUNT(*) > 10
ORDER BY Total_Orders DESC;

-- 22. Representatives with average sales above 1000
SELECT Sales_Rep,
       AVG(Sales_Amount) AS Average_Sales
FROM sales
GROUP BY Sales_Rep
HAVING AVG(Sales_Amount) > 1000
ORDER BY Average_Sales DESC;

-- 23. Discount analysis
SELECT Discount,
       COUNT(*) AS Total_Orders,
       SUM(Sales_Amount) AS Total_Sales,
       AVG(Sales_Amount) AS Average_Sales
FROM sales
GROUP BY Discount
ORDER BY Discount;

-- 24. Top 10 individual sales
SELECT Sales_Rep,
       Region,
       Product_Category,
       Sales_Amount,
       Quantity_Sold
FROM sales
ORDER BY Sales_Amount DESC
LIMIT 10;

-- 25. Complete region performance summary
SELECT Region,
       SUM(Sales_Amount) AS Total_Sales,
       COUNT(*) AS Total_Orders,
       SUM(Quantity_Sold) AS Total_Quantity,
       AVG(Sales_Amount) AS Average_Sales,
       MAX(Sales_Amount) AS Highest_Sale,
       MIN(Sales_Amount) AS Lowest_Sale
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

DESCRIBE sales;