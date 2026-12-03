-- Divides two integers and returns zero for a zero divisor
CREATE FUNCTION SafeDiv(a INT, b INT)
RETURNS FLOAT DETERMINISTIC NO SQL
RETURN IF(b = 0, 0, (a * 1.0E0) / b);
