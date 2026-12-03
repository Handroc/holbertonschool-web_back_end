-- Stores the average correction score for the specified user
DELIMITER $$
CREATE PROCEDURE ComputeAverageScoreForUser(IN p_user_id INT)
BEGIN
    UPDATE users
    SET average_score = (
        SELECT AVG(corrections.score)
        FROM corrections
        WHERE corrections.user_id = p_user_id
    )
    WHERE users.id = p_user_id;
END$$
DELIMITER ;
