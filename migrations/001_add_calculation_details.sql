CREATE TABLE calculation_results_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    Number1 INTEGER,
    Action TEXT,
    Number2 INTEGER,
    result INTEGER NOT NULL
);

INSERT INTO calculation_results_new (
    id,
    timestamp,
    Number1,
    Action,
    Number2,
    result
)
SELECT
    id,
    timestamp,
    NULL,
    NULL,
    NULL,
    result
FROM calculation_results;

DROP TABLE calculation_results;
ALTER TABLE calculation_results_new RENAME TO calculation_results;
