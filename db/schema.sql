-- PlainTender tables. Ran once, as the database owner.
create extension if not exists vector;

create table buyers (
    buyer_id text primary key,
    name     text not null,
    region   text                          -- 'London', 'Scotland', ...
);

create table suppliers (
    supplier_id text primary key,
    name        text not null,
    size        text                       -- 'sme' or 'large'
);

create table notices (
    notice_id     text primary key,        -- 121671-2026
    ocid          text not null,           -- one ID for the whole purchase
    buyer_id      text references buyers,
    notice_type   text,                    -- UK4, UK6, UK7 ...; empty for older law
    law           text not null,           -- '2023 Act' or 'older law'
    title         text,
    description   text,
    category_code text,                    -- 48000000
    category      text,                    -- 'Software package and information systems'
    method        text,                    -- open, selective, limited, direct
    published_at  timestamptz not null
);

create table contracts (
    contract_id        text primary key,   -- ocid + '-' + award number
    ocid               text not null,
    notice_id          text not null references notices,
    title              text,
    status             text not null
        check (status in ('signed', 'won', 'cancelled', 'no_winner')),
    price              numeric(16, 2),     -- without VAT unless flagged; empty if unknown
    price_includes_vat boolean,
    currency           text,
    is_framework       boolean not null,   -- price is a maximum, not money spent
    signed_date        date,
    start_date         date,
    end_date           date,
    published_at       timestamptz not null
);

create table contract_suppliers (
    contract_id text references contracts on delete cascade,
    supplier_id text references suppliers,
    primary key (contract_id, supplier_id)
);

create table doc_chunks (
    chunk_id   bigint generated always as identity primary key,
    source_url text not null,
    title      text not null,
    page_date  date,                       -- when GOV.UK last updated the page
    content    text not null,
    keywords   tsvector generated always as (to_tsvector('english', content)) stored,
    embedding  vector(384) not null
);

create table ingest_runs (
    run_id       bigint generated always as identity primary key,
    updated_from timestamptz not null,
    updated_to   timestamptz not null,
    notices      integer not null,
    finished_at  timestamptz not null default now()
);

create index on notices (ocid);
create index on notices (buyer_id);
create index on contracts (notice_id);
create index on contracts (end_date);
create index on contract_suppliers (supplier_id);
create index on doc_chunks using gin (keywords);
