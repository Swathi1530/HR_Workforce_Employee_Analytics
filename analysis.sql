-- ============================================================
-- HR WORKFORCE & EMPLOYEE ANALYTICS SYSTEM
-- SQL ANALYSIS
-- ============================================================


-- 1. View all employees
SELECT *
FROM employees;


-- 2. Total number of employees
SELECT COUNT(*) AS total_employees
FROM employees;


-- 3. Employees by department
SELECT Department, COUNT(*) AS employee_count
FROM employees
GROUP BY Department
ORDER BY employee_count DESC;


-- 4. Average salary
SELECT AVG(Salary) AS average_salary
FROM employees;


-- 5. Maximum and minimum salary
SELECT
    MAX(Salary) AS maximum_salary,
    MIN(Salary) AS minimum_salary
FROM employees;


-- 6. Average salary by department
SELECT
    Department,
    AVG(Salary) AS average_salary
FROM employees
GROUP BY Department
ORDER BY average_salary DESC;


-- 7. Employee count by gender
SELECT
    Gender,
    COUNT(*) AS employee_count
FROM employees
GROUP BY Gender;


-- 8. Average salary by gender
SELECT
    Gender,
    AVG(Salary) AS average_salary
FROM employees
GROUP BY Gender;


-- 9. Average age
SELECT AVG(Age) AS average_age
FROM employees;


-- 10. Average experience
SELECT AVG(Experience_Years) AS average_experience
FROM employees;


-- 11. Average performance rating
SELECT AVG(Performance_Rating) AS average_performance
FROM employees;


-- 12. Average job satisfaction
SELECT AVG(Job_Satisfaction) AS average_satisfaction
FROM employees;


-- 13. Overtime employees
SELECT
    Overtime,
    COUNT(*) AS employee_count
FROM employees
GROUP BY Overtime;


-- 14. Attrition count
SELECT
    Attrition,
    COUNT(*) AS employee_count
FROM employees
GROUP BY Attrition;


--- 15. Employees who left the company
SELECT *
FROM employees
WHERE Attrition = 'Yes';


-- 16. Highest-paid employees
SELECT
    Employee_ID,
    Name,
    Department,
    Job_Role,
    Salary
FROM employees
ORDER BY Salary DESC;


-- 17. Top-performing employees
SELECT
    Employee_ID,
    Name,
    Department,
    Job_Role,
    Performance_Rating
FROM employees
WHERE Performance_Rating = 5;

-- 18. Employees working overtime
SELECT
    Employee_ID,
    Name,
    Department,
    Job_Role,
    Work_Hours_Per_Week
FROM employees
WHERE Overtime = 'Yes';


-- 19. High-risk employees
SELECT
    Employee_ID,
    Name,
    Department,
    Job_Role,
    Salary,
    Job_Satisfaction,
    Overtime,
    Attrition
FROM employees
WHERE Attrition = 'Yes'
   OR (Job_Satisfaction <= 2 AND Overtime = 'Yes');


-- 20. Department-wise employee and salary analysis
SELECT
    Department,
    COUNT(*) AS employee_count,
    AVG(Salary) AS average_salary,
    AVG(Performance_Rating) AS average_performance,
    AVG(Job_Satisfaction) AS average_satisfaction
FROM employees
GROUP BY Department
ORDER BY average_salary DESC;