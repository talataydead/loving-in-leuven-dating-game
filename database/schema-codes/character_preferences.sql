create table character_preferences
(
    character_preferences_id INTEGER
        primary key autoincrement,
    character_id_fk          INTEGER
        references character,
    gift_id_fk               INTEGER
        references gifts,
    character_preferences_AP INTEGER
);

