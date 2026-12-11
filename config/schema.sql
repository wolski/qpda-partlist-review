-- The QPDA chapters of standards, their sections and the feature rows: one table per
-- tab-separated file in config/, named <table>.tsv.
--
-- qpda loads every file into an in-memory SQLite database built from this schema and stops on
-- the first violation, naming the file and line. A file's header must list the table's columns
-- in this order; an empty cell is NULL. Row order in a file is the order of prompts, reports and
-- views. The tables are created, and shown in the viewer's Tables tab, in this order.
-- PSI terms are checked by qpda against the vocabulary snapshots declared in partlist.yaml.
-- `qpda sync` checks every location against the chapter documents in config/standards/.

-- A chapter of standards: one of rOpenSci's categories, or QPDA's own (qp). Its document in
-- config/standards/ has the chapter's intro under one ## heading, then one ### heading per section.
CREATE TABLE chapters (
  id TEXT PRIMARY KEY,                 -- e.g. general; rOpenSci's category name, or qp
  title TEXT NOT NULL,                 -- the ## heading of the document
  short_title TEXT NOT NULL,           -- for narrow headings, e.g. General
  prefix TEXT NOT NULL UNIQUE,         -- start of section ids and standard codes, e.g. G
  source TEXT NOT NULL CHECK (source IN ('rOpenSci', 'QPDA')),  -- for citation
  location TEXT NOT NULL               -- the ## heading's line, e.g. config/standards/general.md#L4
);

-- A section of a chapter: one ### heading, numbered in document order, e.g. G2 or QP3.
CREATE TABLE sections (
  id TEXT PRIMARY KEY,                 -- prefix and number, e.g. G2
  chapter TEXT NOT NULL REFERENCES chapters (id),
  title TEXT NOT NULL,                 -- the ### heading
  location TEXT NOT NULL               -- the heading's line
);

-- Every standard of every section, sub-items included, each judged Y, N or NA.
CREATE TABLE standards (
  code TEXT PRIMARY KEY,               -- e.g. G2.3a; starts with its section id
  section TEXT NOT NULL REFERENCES sections (id),
  label TEXT NOT NULL,                 -- short title
  location TEXT NOT NULL               -- the entry's line, e.g. config/standards/general.md#L60
);

-- A run: the sections of one chapter that one agent session reviews.
CREATE TABLE runs (
  id TEXT PRIMARY KEY,                 -- e.g. general_code; used in run folders
  chapter TEXT NOT NULL REFERENCES chapters (id),
  title TEXT NOT NULL                  -- e.g. G code
);

-- The sections of each run; every section is in exactly one run of its own chapter.
CREATE TABLE run_sections (
  run TEXT NOT NULL REFERENCES runs (id),
  section TEXT NOT NULL UNIQUE REFERENCES sections (id),
  PRIMARY KEY (run, section)
);

-- What a tool offers, per section; found or not found by the review, never scored.
CREATE TABLE features (
  section TEXT NOT NULL REFERENCES sections (id),
  id TEXT PRIMARY KEY,                 -- e.g. maxlfq
  label TEXT NOT NULL,                 -- exact label reports use
  description TEXT,                    -- what to look for
  class TEXT NOT NULL CHECK (class IN ('standard', 'disputed', 'unsafe')),
  caution TEXT,                        -- why the method is disputed or unsafe
  "references" TEXT,                   -- DOIs behind the caution, separated by semicolons
  prepaired_row TEXT,                  -- matching row of the PrePAIReD table, if any
  UNIQUE (section, label),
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
