SELECT * FROM user;
INSERT INTO user (user_abc, user_firstName, user_lastName, user_isAdmin, user_hash, user_email, user_phoneNumber) VALUES ("abc123", "web", "user", 1, "2137c61db691500a69f58e662eef6328baa7cf010562bee72da1092059c10bc2", "abc123@utsa.edu", 2105551234);
DELETE FROM user WHERE user_abc="abc321";
SELECT COUNT(1) AS "can_login" FROM user WHERE user_abc="abc123";