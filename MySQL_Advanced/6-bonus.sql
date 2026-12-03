-- Adds a correction and creates its project if needed
DELIMITER $$
CREATE PROCEDURE AddBonus(
    IN user_id INT,
    IN project_name VARCHAR(255),
    IN score INT
)
BEGIN
    DECLARE bonus_project_id INT;

    SELECT MIN(projects.id) INTO bonus_project_id
    FROM projects
    WHERE projects.name = project_name;

    IF bonus_project_id IS NULL THEN
        INSERT INTO projects (name) VALUES (project_name);
        SET bonus_project_id = LAST_INSERT_ID();
    END IF;

    INSERT INTO corrections (user_id, project_id, score)
    VALUES (user_id, bonus_project_id, score);
END$$
DELIMITER ;
