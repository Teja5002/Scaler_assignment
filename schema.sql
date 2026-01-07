PRAGMA foreign_keys = ON;

CREATE TABLE organizations (
    org_id TEXT PRIMARY KEY,
    name TEXT,
    domain TEXT
);

CREATE TABLE teams (
    team_id TEXT PRIMARY KEY,
    org_id TEXT,
    name TEXT,
    FOREIGN KEY(org_id) REFERENCES organizations(org_id)
);

CREATE TABLE users (
    user_id TEXT PRIMARY KEY,
    org_id TEXT,
    full_name TEXT,
    email TEXT,
    role TEXT,
    created_at TEXT,
    FOREIGN KEY(org_id) REFERENCES organizations(org_id)
);

CREATE TABLE team_memberships (
    team_id TEXT,
    user_id TEXT,
    PRIMARY KEY(team_id, user_id)
);

CREATE TABLE projects (
    project_id TEXT PRIMARY KEY,
    team_id TEXT,
    name TEXT,
    created_at TEXT
);

CREATE TABLE sections (
    section_id TEXT PRIMARY KEY,
    project_id TEXT,
    name TEXT
);

CREATE TABLE tasks (
    task_id TEXT PRIMARY KEY,
    project_id TEXT,
    section_id TEXT,
    assignee_id TEXT,
    name TEXT,
    description TEXT,
    due_date TEXT,
    completed INTEGER,
    created_at TEXT,
    completed_at TEXT
);

CREATE TABLE comments (
    comment_id TEXT PRIMARY KEY,
    task_id TEXT,
    author_id TEXT,
    content TEXT,
    created_at TEXT
);

CREATE TABLE tags (
    tag_id TEXT PRIMARY KEY,
    name TEXT
);

CREATE TABLE task_tags (
    task_id TEXT,
    tag_id TEXT,
    PRIMARY KEY(task_id, tag_id)
);

CREATE TABLE custom_field_definitions (
    field_id TEXT PRIMARY KEY,
    name TEXT,
    field_type TEXT
);

CREATE TABLE custom_field_values (
    task_id TEXT,
    field_id TEXT,
    value TEXT
);
