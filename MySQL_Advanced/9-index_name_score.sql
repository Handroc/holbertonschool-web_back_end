-- Indexes the first character of each name followed by the score
CREATE INDEX idx_name_first_score ON names (name(1), score);
