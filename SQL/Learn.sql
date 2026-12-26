-- Basic SELECT Statement
Select * From EMPLOYEES; 
Select * From DEPARTMENTS;
-- Selecting Specific Columns 
Select First_Name From EMPLOYEES;
Select Employee_ID,First_Name,Last_Name,Salary From EMPLOYEES;
Select Department_ID,Department_Name From Departments;
-- Arithmetic Expressions
Select Salary+100 From EMPLOYEES;
Select Salary-100 From EMPLOYEES;
Select First_Name,Salary/100 From EMPLOYEES;
Select Hre_Date,Salary*100 From EMPLOYEES;
Select Salary*2+1000 From EMPLOYEES; 
Select 2*(Salary+100) From EMPLOYEES;
-- Defining a Null Value
-- Null is a value that is unavailable, unassigned, unknown, or 
-- inapplicable.
-- Null is not the same as zero or a blank space
Select Commission_pct From EMPLOYEES;
Select Commission_pct+100 From EMPLOYEES;
Select Commission_pct/100 From EMPLOYEES;
Select Commission_pct*100 From EMPLOYEES;
Select Commission_pct-100 From EMPLOYEES;
Select Commission_pct*2+1000 From EMPLOYEES;
Select 2*(Commission_pct+100) From EMPLOYEES;
-- Defining a Column Alias
-- 1) All Characters are Capitels
Select First_Name As Name From EMPLOYEES;
Select First_Name Name From EMPLOYEES;
-- 2) All Characters are Default Naming Convention
Select First_Name "Name" From EMPLOYEES;
Select Salary "Totel Salary" From EMPLOYEES;
-- Concatenation Operator ||
Select First_Name||Last_Name From EMPLOYEES ;
Select First_Name||' '||Last_Name From EMPLOYEES ;
Select Employee_Id||Department_ID From EMPLOYEES;
Select Employee_Id||'-'||Department_ID From EMPLOYEES;
Select First_Name||' '||Last_Name ||' is a '||Job_ID From Employees;
Select 'My Name is '||First_Name||' '||Last_Name As Name From EMPLOYEES;
-- q'[']'
Select q'[I'm ]'||First_Name||' '||Last_Name As Name From EMPLOYEES;
-- Duplicate Rows
Select Distinct Salary From EMPLOYEES;
Select Distinct Commission_Pct From EMPLOYEES;
-- Displaying the Table Structure
DESCRIBE Employees;
Desc Departments;
-----------------------------------------------------------------------------------------
-- Limiting Rows Using a Selection
-- Condition on Numeric Data
Select Salary From EMPLOYEES Where Salary>=17000;
Select Salary From EMPLOYEES Where Salary<=17000;
Select Salary From EMPLOYEES Where Salary>17000;
Select Salary From EMPLOYEES Where Salary<17000;
Select Salary From EMPLOYEES Where Salary=17000;
-- Not Equal
Select Salary From EMPLOYEES Where Salary!=17000;
Select Salary From EMPLOYEES Where Salary<>17000;
-- Between (Lower Number ) and (Upper Number)
Select Salary From EMPLOYEES Where Salary BETWEEN 9000 and 17000;
-- In Use For Identify Specific Numbers in(sets,.....)
Select Salary From EMPLOYEES Where Salary in (17000,24000,9000,6000);
-- Null Values
Select Commission_pct From EMPLOYEES Where COMMISSION_PCT is NULL;
-- Not (Col_Name) is Null
Select Commission_pct From EMPLOYEES Where Not COMMISSION_PCT is NULL;
Select Salary From EMPLOYEES Where Salary Not in (17000,24000,9000,6000);
-- Condition on Textural Data
Select First_Name From EMPLOYEES Where First_Name='Steven';
-- Like For Characters First Character is Uppear Case and Other Lower Case
Select First_Name From EMPLOYEES Where First_Name Like 'S%';
-- Second Character a
Select First_Name From EMPLOYEES Where First_Name like '_a%';
-- Third Character a
Select First_Name From EMPLOYEES Where First_Name like '__a%';
-- Fourth Character a
Select First_Name From EMPLOYEES Where First_Name like '___a%';
-- Fouth String an
Select First_Name From EMPLOYEES Where First_Name like '___an%';
-- Any Position Contain an
Select First_Name From EMPLOYEES Where First_Name like '%an%';
Select First_Name From EMPLOYEES Where First_Name In ('Steven','Susan','Allan');
Select First_Name From EMPLOYEES Where First_Name Not In ('Steven','Susan','Allan');
-- Or and And Logic
Select First_Name,Salary From Employees Where First_Name like 'S%' And Salary<9000;
Select First_Name,Salary From Employees Where First_Name like 'S%' Or Salary<9000;
-- First And Operations Second Will Be OR Operation
Select First_Name,Job_ID,Salary From EMPLOYEES
Where Job_ID='SA_REP' or Job_Id='AD_PRES' AND Salary>=15000;
-- is Same as 
Select First_Name,Job_ID,Salary From EMPLOYEES
Where Job_ID='SA_REP' or (Job_Id='AD_PRES' AND Salary>=15000);
Select First_Name,Job_ID,Salary From EMPLOYEES
Where (Job_ID='SA_REP' or Job_Id='AD_PRES') AND Salary>=15000;
-- Sorting rows using the ORDER BY clause
-- Default is Ascending From Lower to Upper
Select First_Name , Salary From EMPLOYEES ORDER by Salary asc;
-- Descending From Upper To Lower
Select First_Name,Salary From EMPLOYEES Order by Salary DESC;
-- Sorting Date is Year>Month>Day
Select Hire_Date From EMPLOYEES order by Hire_Date ;
-- Sorting Alphabets From a to z or A to Z
Select First_Name From EMPLOYEES order by First_Name;
-- Decimal Values
Select Commission_pct From EMPLOYEES Order By Commission_pct;
-- Condition + Order in Arrange
Select First_Name , Salary From EMPLOYEES Where First_Name like 'S%' order by Salary;
-- Sorting by column alias:
Select First_Name , 2*(Salary+10) As New_Salary From EMPLOYEES order by New_Salary;
-- Sorting by using the column’s numeric position:
Select First_Name,Salary,Department_Id From EMPLOYEES Where First_Name like 'M%'
order by 3 Desc;  
-- Sorting by multiple columns Groub Order 1 -> 2
Select First_Name,Salary ,Department_Id From EMPLOYEES Where First_Name like 'S%'
order by 2,3;
Select First_Name,Salary ,Department_Id From EMPLOYEES Where First_Name like 'S%'
order by Salary,Department_Id;
-- Substitution Variables
-- Input Number (Integer) 
Select First_Name , Salary From EMPLOYEES Where Salary>=&Enter_Salary;
-- Input Number (Decimal) 
-- Select Commission_pct From EMPLOYEES Where COMMISSION_PCT is & Enter_Number;
Select Commission_pct From EMPLOYEES Where COMMISSION_PCT= &Enter_Number;
-- Input String
Select First_Name From Employees Where First_Name = '&Enter_Name';
Select First_Name From Employees Where First_Name like '&Name%';
Select First_Name From Employees Where First_Name like '_&Name1%';
Select First_Name From Employees Where First_Name like '__&Name2%';
Select First_Name From Employees Where First_Name like '___&Name3%';
Select First_Name From Employees Where First_Name like '%&Name4%';
-- Input Date
Select Hire_Date From Employees;
Select Hire_Date From Employees Where Hire_Date='&Date1';
Select Hire_Date From employees Where Hire_Date='&Enter_Date';
Select Hire_Date From employees Where Hire_date like '&Enter_Day%';
Select Hire_Date From employees Where Hire_date like '%&Enter_Month%';
Select Hire_Date From employees Where Hire_date like '%&Enter_Year';
-- Using Arithmetic Operators with Dates
Select Sysdate From Dual;
Select Sysdate,Hire_Date,round((Sysdate-Hire_Date)) Days,
round((Sysdate-Hire_Date)/7) Weeks,
round((Sysdate-Hire_Date)/30) Months,
round((Sysdate-Hire_Date)/365) Years
From employees;
-- Date functions 
-----------------------------------------------------------------------------------------
-- Case-Conversion Functions
-- Upper Case Letters
Select First_Name,upper(First_Name) From Employees;
Select First_name From Employees Where Upper(First_Name)='STEVEN';
-- Lower Case Letters
Select First_Name,lower(First_Name) From Employees;
-- Default Initcap
Select First_Name,Initcap(First_Name) From Employees;
-- Character-Manipulation Functions
-- Length()
Select First_Name ,length(First_Name) From Employees;
Select Salary ,length(Salary) From Employees;  
Select Commission_pct,length(Commission_pct) From Employees;
-- Instr() 1 Base Indexing -> Meaning Start From 1 Index
Select First_Name,instr(First_Name,'a') From Employees;
Select First_Name ,instr(First_NAME,'an') From Employees;
Select Salary,instr(Salary,'0') From Employees;
Select Salary,instr(Salary,'1') From Employees;
-- Substr()
Select Job_ID,substr(Job_ID,1,2) From Employees;
Select Job_ID,substr(Job_ID,1,1) From Employees;
Select Job_ID,substr(Job_ID,4) From Employees;
-- Concat( Here Contain Two Arguments Only) 
Select First_Name,Last_Name,Concat(First_Name,Last_Name) From Employees;
Select Employee_Id,Department_Id,Concat(Employee_Id,Department_Id) From Employees;
-- Lpad()
Select First_Name ,Lpad(First_Name,10,'@') From Employees;
-- Rpad()
Select First_Name ,Rpad(First_Name,10,'#') From Employees;
Select Salary ,Rpad(Salary,6,0)From Employees;
Select Salary ,Rpad(Salary,6,'0')From Employees;
-- Replace()
Select Phone_Number,Replace(Phone_Number,substr(Phone_Number,1,3),'011') From Employees;
Select First_Name ,Replace(First_Name,'an','$') From Employees 
Where First_Name like '%an%';
-- Trim()
Select First_Name , Trim('S' From First_Name) From Employees Where First_Name like 'S%';
-- Number Functions
-- Round() -> Incresing Value From 5 
Select Salary,Salary/110 As New_Salary,Round(Salary/110,1) As Round_Salary From Employees; 
Select Salary,Salary/110 As New_Salary,Round(Salary/110,2) As Round_Salary From Employees; 
Select Salary,Round(Salary/110,3) As Round_Salary,Salary/110 As New_Salary From Employees;
-- Trunc() 
Select Salary,Salary/110 As New_Salary,Trunc(Salary/110,1) As Round_Salary From Employees; 
Select Salary,Salary/110 As New_Salary,Trunc(Salary/110,2) As Round_Salary From Employees; 
Select Salary,Trunc(Salary/110,3) As Round_Salary,Salary/110 As New_Salary From Employees;
-- mod()-> Reminder
Select Employee_Id,Salary, Mod(Salary,Employee_Id) From Employees;
-- Notes For Round
Select round(45.654,0) From Dual ;
Select round(45.654,1) From Dual ;
Select round(45.654,2) From Dual ;
Select round(45.654,3) From Dual ;
Select round(45.654,-2) From Dual ;
Select round(45.654,-1) From Dual ;
Select round(44.654,-1) From Dual ;
Select round(456.654,-1) From Dual ;
Select round(453.654,-1) From Dual ;
Select round(456.654,-2) From Dual ;
Select round(446.654,-2) From Dual ;
Select round(456.654,-3) From Dual ;
Select Trunc(45.654,0) From Dual ;
Select Trunc(45.654,1) From Dual ;
Select Trunc(45.654,2) From Dual ;
Select Trunc(45.654,3) From Dual ;
Select Trunc(45.654,-2) From Dual ;
Select Trunc(45.654,-1) From Dual ;
Select Trunc(44.654,-1) From Dual ;
Select Trunc(456.654,-1) From Dual ;
Select Trunc(453.654,-1) From Dual ;
Select Trunc(456.654,-2) From Dual ;
Select Trunc(446.654,-2) From Dual ;
Select Trunc(456.654,-3) From Dual ;
-- Working with dates
----------------------------------------------------------------------------
-- Types of Group Functions
-- Numbers 
-- Max()
Select Max(Salary) as Max From Employees;
-- Min()
Select Min(Salary) as Min From Employees;
-- Sum() Without Distinct 
Select Sum(Salary) as Sum From Employees;
-- Sum With Distinct
Select Sum(Distinct Salary) From Employees;
-- Avg() Without Distinct
Select round(Avg(Salary),2) From Employees;
-- Avg() With Distinct
Select round(Avg(distinct Salary),2) From Employees;
SELECT 
    X,
    X_Bar,
    "X - X̄",
    "(X - X̄)^2",
    SUM("(X - X̄)^2") OVER() AS Sum_X_minus_Xbar_Squared
FROM (
    SELECT 
        Salary AS X,
        AVG(Salary) OVER() AS X_Bar,
        Salary - AVG(Salary) OVER() AS "X - X̄",
        POWER(Salary - AVG(Salary) OVER(), 2) AS "(X - X̄)^2"
    FROM Employees
);
-- VARIANCE
Select VARIANCE(Salary) From Employees;
-- Standard Deviation STDDEV
Select STDDEV(Salary) From Employees;
-- Group Function Condition
Select First_Name,Salary From Employees Where First_Name like 'S%';
Select Max(Salary),Min(Salary),Sum(Salary),Avg(Salary),VARIANCE(Salary)
,STDDEV(Salary) From Employees Where First_Name like 'S%';
-- Strings alphabets
Select Max(First_Name),Min(First_Name) From Employees;
-- Count()
Select Count(*) From Employees;
Select Count(*) From Employees Where Department_Id=80;
Select Count(*) From Employees Where First_Name like 'S%';
-- Difference in Null Value Count Not Count Null Value
Select Count(Commission_Pct) From Employees;
-- Count(*) Count All Records Even if This Cell Record Contain Null Value
Select Round(Sum(Commission_Pct)/count(*),3) From Employees;
Select Round(Avg(NVL(Commission_Pct,0)),3) From Employees; 
-- Count(Col_Name) Count Records That Not Cobntain Null Value in Cell
Select Round(Sum(Commission_Pct)/count(Commission_Pct),3) From Employees;
Select Round(Avg(Commission_Pct),3) From Employees;
-- 1
Select count(*) From Employees;
-- 2
Select count(Manager_Id) From Employees;
-- Distinct Count
Select Distinct Department_Id From Employees;
Select Count(Distinct Department_Id) From Employees;
-- Group Rows Function
-- One Columns Grouped
Select Department_Id ,Max(Salary),Min(Salary),Sum(Salary),Count(Salary),Round(Avg(Salary)),
Round(Variance(Salary)), Round(Stddev(Salary)) From Employees group by Department_Id
Order by 1; 
-- More Than On Column
Select Department_ID,Job_Id,Max(Salary) From Employees Group by Department_ID,Job_Id
order by 1;
-- Over(Partition by Col_Name)
Select Department_Id,Salary,Max(Salary)Over(Partition by Department_Id) ,Count(*) Over(Partition by Department_Id) From Employees ;
-- Having Condition
Select Department_Id,Max(Salary) From Employees Where Department_Id=80 
and First_Name Like 'S%' group by Department_Id;
Select Department_Id,Max(Salary) From Employees Where First_Name Like 'S%' group by Department_Id;
-- Error Query We Can Use Groub Function as Condition Must Use Having
Select Department_Id,Max(Salary) From Employees 
Where Max(Salary)>9000 group by Department_Id;
-- Solve
Select Department_Id,Max(Salary) From Employees 
group by Department_Id Having Max(Salary)>9000;
SELECT *
FROM (
    SELECT 
        Department_Id,
        Salary,
        MAX(Salary) OVER (PARTITION BY Department_Id) AS Max_Salary,
        MIN(Salary) OVER (PARTITION BY Department_Id) AS Min_Salary
    FROM Employees
)
WHERE Max_Salary > 9000 order by Department_Id;
-- Important Note
-- SELECT ... First
-- FROM ... Second
-- WHERE ... Third 
-- GROUP BY ... Fourth
-- HAVING ... Fifth
-- ORDER BY ... Sixth
-----------------------------------------------------------------------------------------
--  • The NATURAL JOIN clause is based on all columns in the 
-- two tables that have the same name.
--  • It selects rows from the two tables that have equal values in 
-- all matched columns.
--  • If the columns having the same names have different data 
-- types, an error is returned
-------------------------------------
-- 1) Natural Join
Select Department_Id,Department_Name,Location_Id,city From Locations natural Join 
Departments;
Select Country_Id,city,Country_Name From Countries natural Join Locations;
-- 2) Using 
Select First_Name,Last_Name,Department_Id,Department_Name From Employees join Departments
using(Department_Id) ;
Select First_Name,Last_Name,Manager_Id,Department_Name From Employees join Departments
using(Manager_Id) ;
-- 3) on 
Select e2.Last_Name,
e1.Last_Name ,
e2.Manager_Id 
From Employees e1 Left join Employees e2 
on (e1.Employee_Id=e2.Manager_Id) Where e1.Last_Name ='King';
SELECT Distinct Salary
FROM (
    SELECT Salary
    FROM employees
    ORDER BY salary DESC
)
WHERE ROWNUM <= 6;

SELECT 
    DEPARTMENT_ID,
    SUM(SALARY)      AS sum,
    AVG(SALARY)      AS mean,
    MAX(SALARY)      AS max,
    MIN(SALARY)      AS min,
    VARIANCE(SALARY) AS var,
    STDDEV(SALARY)   AS std,
    COUNT(SALARY)    AS count
FROM employees
GROUP BY DEPARTMENT_ID
ORDER BY DEPARTMENT_ID;
Select * From Employees;
---------------------------------------------------------------------------------------------
-- Using a Subquery
Select First_Name,Salary From Employees 
Where Salary>(Select Salary From Employees Where First_Name='Lex');
Select First_Name,Salary,Job_Id From Employees 
Where Job_Id =(Select Job_Id From Employees Where Last_Name='Abel') and
Salary > (Select Salary From Employees Where Last_Name = 'Abel');
Select Distinct Salary From
(Select Salary From Employees Where Rownum<=6 order by 1 Desc);
Select First_Name,Last_Name,Phone_Number,Email From Employees Where 
Salary=(Select Min(Salary) From Employees);
---------------------------------------------------
Select Department_Id,Max(Salary) From Employees group by Department_Id Order by 1 Desc;
Select First_Name,Last_Name,Salary,Department_Name From Employees join Departments Using(Department_Id) 
Where Salary=10000;
-----------------------------------------------------------------------------------
Select * From Job_history;
Select Employee_Id,Start_Date,End_Date,Job_Id,Department_Id,Department_Name
From Job_History join Departments using(Department_ID) Order by 1;


Select Employee_Id,Job_Id From Employees
union 
Select Employee_Id,Job_Id From Job_History order by 1;

Select Employee_Id,Job_Id From Employees
union all
Select Employee_Id,Job_Id From Job_History order by 1;


Select Employee_Id,Job_Id From Employees 
Intersect
Select Employee_Id,Job_Id From Job_History order by 1; 


Select Employee_Id,Job_Id From Employees 
minus
Select Employee_Id,Job_Id From Job_History order by 1; 



Select Employee_Id,Job_Id,Salary,First_Name From Employees 
Union all
Select Employee_Id,Job_Id,0,'NULL' From Job_History order by 1; 
-----------------------------------------------------------------------------------
-- DML
-- Insert Statement
Insert 
-----------------------------------------------------------------------------
-- What is The Difference  Between Truncate , Delete and Drop





























 




















 