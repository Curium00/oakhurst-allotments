CREATE TABLE plots (plot TEXT PRIMARY KEY, holder TEXT NOT NULL, crop TEXT NOT NULL);
CREATE TABLE bookings (plot TEXT NOT NULL, day TEXT NOT NULL, slot TEXT NOT NULL, tool TEXT NOT NULL);

INSERT INTO plots VALUES
    ('A01', 'Bea Lindqvist', 'garlic'),
    ('A02', 'Tomasz Wren', 'leeks'),
    ('A03', 'Priya Halloran', 'broad beans'),
    ('B01', 'Joel Mbatha', 'rhubarb'),
    ('B02', 'Ines Carvalho', 'leeks'),
    ('B03', 'Harold Fenwick', 'winter squash'),
    ('C01', 'Mei Arkwright', 'kale');

INSERT INTO bookings VALUES
    ('A01', '2026-11-07', 'am', 'rotavator'),
    ('A01', '2026-11-21', 'pm', 'shredder'),
    ('B02', '2026-11-14', 'am', 'rotavator'),
    ('C01', '2026-11-28', 'am', 'wheelbarrow');
