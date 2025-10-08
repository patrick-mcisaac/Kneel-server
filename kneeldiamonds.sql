-- RUN THIS BLOCK TO DELETE

DELETE FROM Metals;
DELETE FROM Sizes;
DELETE FROM Styles;
DELETE FROM Orders;

DROP TABLE IF EXISTS Metals;
DROP TABLE IF EXISTS Sizes;
DROP TABLE IF EXISTS Styles;
DROP TABLE IF EXISTS Orders;

-- END BLOCK

-- RUN THE REST TO SEED DB

CREATE TABLE `Metals`
(
    `id` INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    `metal` TEXT,
    `price` INTEGER NOT NULL
);

CREATE TABLE `Sizes`
(
    `id` INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    `carets` INTEGER NOT NULL,
    `price` INTEGER NOT NULL
);

CREATE TABLE `Styles`
(
    `id` INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    `style` TEXT,
    `price` INTEGER NOT NULL 
);

CREATE TABLE `Orders`
(
    `id` INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    `timestamp` CURRENT_TIMESTAMP,
    `metal_id` INTEGER NOT NULL,
    `size_id` INTEGER NOT NULL,
    `style_id` INTEGER NOT NULL,
    FOREIGN KEY(`metal_id`) REFERENCES `Metals`(`id`),
    FOREIGN KEY(`size_id`) REFERENCES `Sizes`(`id`),
    FOREIGN KEY(`style_id`) REFERENCES `Styles`(`id`)
);

INSERT INTO `Metals` (metal, price)
    VALUES ("Sterling Silver", 100);

INSERT INTO `Metals` (metal, price)
    VALUES ("Gold", 300);

INSERT INTO `Metals` (metal, price)
    VALUES ("Platinum", 500);

INSERT INTO `Metals` (metal, price)
    VALUES ('Diamond', 700);


INSERT into `Sizes` (carets, price)
    VALUES (0.5, 200);

INSERT INTO `Sizes` (carets, price)
    VALUES (1, 250);

INSERT INTO `Sizes` (carets, price)
    VALUES (5, 400);

INSERT INTO `Sizes` (carets, price)
    VALUES (14, 800);


INSERT INTO `Styles` (style, price)
    VALUES ('Necklace', 200);

INSERT INTO `Styles` (style, price)
    VALUES ('Ring', 100);

INSERT INTO `Styles` (style, price)
    VALUES ('Bracelet', 150);


INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 2, 1, 3);

INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 1, 3, 2);

INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 3, 4, 1);

INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 2, 3, 1);

INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 4, 4, 3);

INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 2, 3, 3);

INSERT INTO `Orders` (timestamp, metal_id, size_id, style_id)
    VALUES (CURRENT_TIMESTAMP, 1, 1, 3);
