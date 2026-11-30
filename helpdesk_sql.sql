-- ==========================================
-- Smart IT Helpdesk Analytics & Assistant
-- ==========================================
-- Author: Makam Girish
-- Database: MySQL 8.0
-- Description:
-- Complete SQL Practical for Helpdesk Analytics
-- ==========================================


-- ==========================================
-- CREATE TABLE
-- ==========================================

CREATE TABLE helpdesk_tickets (
    ticket_id INT PRIMARY KEY,
    employee VARCHAR(50),
    department VARCHAR(20),
    category VARCHAR(20),
    priority VARCHAR(20),
    status VARCHAR(20),
    resolution_hours INT,
    sla_hours INT
);


-- ==========================================
-- INSERT DATA
-- ==========================================

INSERT INTO helpdesk_tickets
(ticket_id, employee, department, category, priority, status, resolution_hours, sla_hours)
VALUES
(101,'Rahul','HR','Hardware','High','Closed',6,8),
(102,'Priya','Finance','Software','Medium','Closed',30,24),
(103,'Amit','IT','Access','High','Open',NULL,4),
(104,'Neha','Sales','Network','Critical','Closed',5,4),
(105,'Rohan','HR','Software','Low','Closed',20,48),
(106,'Anjali','Finance','Hardware','Medium','Closed',12,24),
(107,'Arjun','Sales','Access','High','Closed',3,4),
(108,'Meera','IT','Network','Medium','Open',NULL,8),
(109,'Kabir','Finance','Access','Critical','Closed',10,8),
(110,'Isha','HR','Network','Low','Closed',40,48),
(111,'Dev','IT','Hardware','High','Closed',9,8),
(112,'Sara','Sales','Software','Medium','Closed',18,24),
(113,'Nikhil','Finance','Network','High','Open',NULL,12),
(114,'Pooja','HR','Access','Medium','Closed',7,8),
(115,'Vikram','IT','Software','Critical','Closed',2,4),
(116,'Tara','Sales','Hardware','Low','Open',NULL,24);


-- ==========================================
-- TASK 1
-- Total Tickets
-- ==========================================

SELECT COUNT(*) AS total_tickets
FROM helpdesk_tickets;


-- ==========================================
-- TASK 2
-- Open and Closed Tickets
-- ==========================================

SELECT
    status,
    COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY status;


-- ==========================================
-- TASK 3
-- Priority Counts
-- ==========================================

SELECT
    priority,
    COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY priority
ORDER BY ticket_count DESC;


-- ==========================================
-- TASK 4
-- Department Counts
-- ==========================================

SELECT
    department,
    COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY department;


-- ==========================================
-- TASK 5
-- Category Counts
-- ==========================================

SELECT
    category,
    COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY category;


-- ==========================================
-- TASK 6
-- Average Resolution Time
-- ==========================================

SELECT
    ROUND(AVG(resolution_hours),2) AS average_resolution_time
FROM helpdesk_tickets
WHERE status = 'Closed';


-- ==========================================
-- TASK 7
-- SLA Breached Tickets
-- ==========================================

SELECT
    ticket_id,
    employee,
    resolution_hours,
    sla_hours
FROM helpdesk_tickets
WHERE status = 'Closed'
AND resolution_hours > sla_hours;


-- ==========================================
-- TASK 8
-- Total SLA Breaches
-- ==========================================

SELECT
    COUNT(*) AS total_sla_breaches
FROM helpdesk_tickets
WHERE status = 'Closed'
AND resolution_hours > sla_hours;


-- ==========================================
-- TASK 9
-- Critical Priority Tickets
-- ==========================================

SELECT *
FROM helpdesk_tickets
WHERE priority = 'Critical';


-- ==========================================
-- TASK 10
-- Open High Priority Tickets
-- ==========================================

SELECT *
FROM helpdesk_tickets
WHERE status = 'Open'
AND priority = 'High';


-- ==========================================
-- TASK 11
-- Department Ticket Counts
-- ==========================================

SELECT
    department,
    COUNT(*) AS total_tickets
FROM helpdesk_tickets
GROUP BY department
ORDER BY total_tickets DESC;


-- ==========================================
-- TASK 12
-- SLA Status using CASE
-- ==========================================

SELECT
    ticket_id,
    employee,
    status,
    resolution_hours,
    sla_hours,
    CASE
        WHEN status = 'Closed'
             AND resolution_hours > sla_hours
        THEN 'Breached'
        ELSE 'Within SLA'
    END AS sla_status
FROM helpdesk_tickets;


-- ==========================================
-- TASK 13
-- HAVING Clause
-- ==========================================

SELECT
    department,
    COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY department
HAVING COUNT(*) >= 4;


-- ==========================================
-- TASK 14
-- Subquery
-- Tickets Above Average Resolution Time
-- ==========================================

SELECT *
FROM helpdesk_tickets
WHERE resolution_hours >
(
    SELECT AVG(resolution_hours)
    FROM helpdesk_tickets
    WHERE status = 'Closed'
);


-- ==========================================
-- TASK 15
-- ROW_NUMBER Window Function
-- ==========================================

SELECT
    ticket_id,
    employee,
    resolution_hours,
    ROW_NUMBER() OVER
    (
        ORDER BY resolution_hours DESC
    ) AS resolution_rank
FROM helpdesk_tickets
WHERE resolution_hours IS NOT NULL;


-- ==========================================
-- TASK 16
-- RANK Window Function
-- ==========================================

SELECT
    ticket_id,
    employee,
    resolution_hours,
    RANK() OVER
    (
        ORDER BY resolution_hours DESC
    ) AS rank_position
FROM helpdesk_tickets
WHERE resolution_hours IS NOT NULL;


-- ==========================================
-- TASK 17
-- DENSE_RANK Window Function
-- ==========================================

SELECT
    ticket_id,
    employee,
    resolution_hours,
    DENSE_RANK() OVER
    (
        ORDER BY resolution_hours DESC
    ) AS dense_rank_position
FROM helpdesk_tickets
WHERE resolution_hours IS NOT NULL;


-- ==========================================
-- TASK 18
-- Top 3 Longest Resolution Times
-- ==========================================

SELECT
    ticket_id,
    employee,
    resolution_hours
FROM helpdesk_tickets
WHERE resolution_hours IS NOT NULL
ORDER BY resolution_hours DESC
LIMIT 3;


-- ==========================================
-- TASK 19
-- Resolution Time Classification
-- ==========================================

SELECT
    ticket_id,
    employee,
    resolution_hours,
    CASE
        WHEN resolution_hours >= 24 THEN 'High'
        WHEN resolution_hours >= 8 THEN 'Medium'
        ELSE 'Low'
    END AS resolution_group
FROM helpdesk_tickets
WHERE resolution_hours IS NOT NULL;


-- ==========================================
-- TASK 20
-- Final Management Summary Report
-- ==========================================

SELECT
    COUNT(*) AS total_tickets,

    SUM(
        CASE
            WHEN status = 'Open'
            THEN 1
            ELSE 0
        END
    ) AS open_tickets,

    SUM(
        CASE
            WHEN status = 'Closed'
            THEN 1
            ELSE 0
        END
    ) AS closed_tickets,

    SUM(
        CASE
            WHEN status = 'Closed'
                 AND resolution_hours > sla_hours
            THEN 1
            ELSE 0
        END
    ) AS sla_breaches,

    ROUND(
        AVG(
            CASE
                WHEN status = 'Closed'
                THEN resolution_hours
            END
        ), 2
    ) AS average_resolution_hours

FROM helpdesk_tickets;