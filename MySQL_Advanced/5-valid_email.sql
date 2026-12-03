-- Resets email validation when the stored email changes
DELIMITER $$
CREATE TRIGGER reset_valid_email
BEFORE UPDATE ON users
FOR EACH ROW
BEGIN
    IF CAST(OLD.email AS BINARY) <> CAST(NEW.email AS BINARY) THEN
        SET NEW.valid_email = 0;
    END IF;
END$$
DELIMITER ;
