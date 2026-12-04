create table location
(
    location_id      INTEGER
        primary key autoincrement,
    date_ideas_ID_FK INTEGER
        references date_ideas,
    name             TEXT not null,
    location_AP      INTEGER
);

