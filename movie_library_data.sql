-- Создание таблиц
CREATE TABLE directors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    country VARCHAR(100)
);

CREATE TABLE actors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    birth_year INT
);

CREATE TABLE movies (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200),
    year INT,
    rating DECIMAL(3,1),
    director_id INT,
    FOREIGN KEY (director_id) REFERENCES directors(id)
);

CREATE TABLE reviews (
    id SERIAL PRIMARY KEY,
    movie_id INT,
    review TEXT,
    score INT,
    FOREIGN KEY (movie_id) REFERENCES movies(id)
);

-- Данные
INSERT INTO directors (name, country)
VALUES
('Christopher Nolan', 'UK'),
('James Cameron', 'Canada'),
('Steven Spielberg', 'USA'),
('Quentin Tarantino', 'USA'),
('Martin Scorsese', 'USA'),
('Peter Jackson', 'New Zealand');

INSERT INTO actors (name, birth_year)
VALUES
('Leonardo DiCaprio', 1974),
('Matthew McConaughey', 1969),
('Kate Winslet', 1975),
('Brad Pitt', 1963),
('Morgan Freeman', 1937),
('Samuel L. Jackson', 1948),
('Tom Hanks', 1956);

INSERT INTO movies (title, year, rating, director_id)
VALUES
('Inception', 2010, 8.8, 1),
('Interstellar', 2014, 8.6, 1),
('Titanic', 1997, 7.8, 2),
('Jurassic Park', 1993, 8.1, 3),
('Pulp Fiction', 1994, 8.9, 4),
('Django Unchained', 2012, 8.4, 4),
('The Wolf of Wall Street', 2013, 8.2, 5),
('The Lord of the Rings: The Fellowship of the Ring', 2001, 8.8, 6);

INSERT INTO reviews (movie_id, review, score)
VALUES
(1, 'Amazing sci-fi movie!', 9),
(2, 'Very emotional and deep film.', 10),
(3, 'Classic love story.', 8),
(4, 'Dinosaurs are terrifying and amazing!', 9),
(5, 'Tarantino at his best.', 10),
(6, 'Intense and entertaining western.', 9),
(7, 'Brilliant storytelling and acting.', 8),
(8, 'Epic fantasy adventure.', 10);