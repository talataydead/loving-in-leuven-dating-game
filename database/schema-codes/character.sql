create table character
(
    character_id          INTEGER
        primary key autoincrement,
    name                  TEXT not null,
    character_type        TEXT,
    gender                TEXT,
    age                   INTEGER,
    origin                TEXT,
    faculty               TEXT,
    course                TEXT,
    political_affiliation TEXT,
    proximity             INTEGER,
    religion              TEXT
);

