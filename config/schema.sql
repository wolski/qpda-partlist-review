-- The QPDA part list: one table per tab-separated file in config/, named <table>.tsv.
--
-- qpda loads every file into an in-memory SQLite database built from this schema and stops on
-- the first violation, naming the file and line. A file's header must list the table's columns
-- in this order; an empty cell is NULL. Row order in a file is the order of prompts, reports and
-- views. The tables are created, and shown in the viewer's Tables tab, in this order.
-- PSI terms are checked by qpda against the vocabulary snapshots declared in partlist.yaml.

-- The parts a tool is reviewed in, one review run per part.
CREATE TABLE parts (
  id TEXT PRIMARY KEY,                 -- e.g. missing_values; used in tool entries and run folders
  title TEXT NOT NULL,                 -- e.g. Missing values
  short_title TEXT,                    -- for narrow headings; NULL: the title
  covers TEXT NOT NULL                 -- what the part covers, given to the reviewer
);

-- Every standard a review judges, each with its own verdict Y, N or NA. Its text is at location:
-- rOpenSci's in our pinned copy of their book, standards/<chapter>.md; QPDA's own in
-- config/qpda-standards.md, written in the same structure. Prompts quote the text from there.
CREATE TABLE standards (
  code TEXT PRIMARY KEY,               -- e.g. G1.0 (rOpenSci) or FLT-UNB-LABELS (QPDA)
  source TEXT NOT NULL CHECK (source IN ('rOpenSci', 'QPDA')),
  label TEXT NOT NULL,                 -- short title
  location TEXT NOT NULL               -- the standard's line, e.g. standards/general.md#L60
);

-- Which standards each part is judged on, in the order of the part's review.
CREATE TABLE part_standards (
  part TEXT NOT NULL REFERENCES parts (id),
  standard TEXT NOT NULL REFERENCES standards (code),
  PRIMARY KEY (part, standard)
);

-- What a tool offers, per part; found or not found by the review, never scored.
CREATE TABLE features (
  part TEXT NOT NULL REFERENCES parts (id),
  id TEXT PRIMARY KEY,                 -- e.g. maxlfq
  label TEXT NOT NULL,                 -- exact label reports use
  description TEXT,                    -- what to look for
  class TEXT NOT NULL CHECK (class IN ('standard', 'disputed', 'unsafe')),
  caution TEXT,                        -- why the method is disputed or unsafe
  "references" TEXT,                   -- DOIs behind the caution, separated by semicolons
  prepaired_row TEXT,                  -- matching row of the PrePAIReD table, if any
  UNIQUE (part, label),
  CHECK ((class = 'standard') = (caution IS NULL))
);

-- Links from feature rows to PSI terms.
CREATE TABLE feature_terms (
  feature TEXT NOT NULL REFERENCES features (id),
  snapshot TEXT NOT NULL,              -- vocabulary id in partlist.yaml
  term_id TEXT NOT NULL,               -- term in that snapshot
  relation TEXT NOT NULL CHECK (relation IN ('exact', 'narrower', 'broader', 'related')),
  PRIMARY KEY (feature, snapshot, term_id)
);
