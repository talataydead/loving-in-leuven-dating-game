create table available_for
(
    available_for_id INTEGER
        primary key autoincrement,
    date_idea_fk     INTEGER
        references date_ideas,
    character_id_fk  INTEGER
        references character
);

