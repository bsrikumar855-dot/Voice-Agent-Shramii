-- Tables from SPEC.md section 5. The caller selects the schema (search_path) first.
CREATE TABLE IF NOT EXISTS customers (
  customer_id text PRIMARY KEY, name text NOT NULL, phone text NOT NULL UNIQUE,
  address text NOT NULL,
  language text NOT NULL DEFAULT 'en', do_not_call boolean NOT NULL DEFAULT false, do_not_call_at timestamptz);

CREATE TABLE IF NOT EXISTS technicians (technician_id text PRIMARY KEY, name text NOT NULL);

CREATE TABLE IF NOT EXISTS visits (
  visit_id text PRIMARY KEY, customer_id text NOT NULL REFERENCES customers, service_date date NOT NULL,
  status text NOT NULL DEFAULT 'booked' CHECK (status IN ('booked','confirmed','held','cancelled')),
  reason text, appliance text, problem text, landmark text,
  updated_at timestamptz NOT NULL DEFAULT now(), UNIQUE (visit_id, service_date));

-- One row per technician slot. A row can hold one visit, so a slot cannot be booked twice.
CREATE TABLE IF NOT EXISTS schedule (
  technician_id text NOT NULL REFERENCES technicians, service_date date NOT NULL,
  window_start time NOT NULL CHECK (window_start IN ('09:00','11:00','14:00','16:00')),
  visit_id text UNIQUE, open_reason text,
  FOREIGN KEY (visit_id, service_date) REFERENCES visits (visit_id, service_date),
  PRIMARY KEY (technician_id, service_date, window_start));

CREATE TABLE IF NOT EXISTS waitlist (
  waitlist_id text PRIMARY KEY, customer_id text NOT NULL REFERENCES customers, position int NOT NULL UNIQUE,
  accepted_window time NOT NULL, appliance text, problem text, landmark text,
  status text NOT NULL DEFAULT 'waiting' CHECK (status IN ('waiting','promoted')),
  visit_id text REFERENCES visits, reason text);

CREATE TABLE IF NOT EXISTS call_responses (
  event_id text PRIMARY KEY, visit_id text NOT NULL REFERENCES visits, attempt int NOT NULL,
  kind text NOT NULL CHECK (kind IN ('key','text','no_answer','human_resolution','finalize')), value text,
  outcome jsonb,
  received_at timestamptz NOT NULL DEFAULT now(), processed_at timestamptz);

CREATE TABLE IF NOT EXISTS handoffs (
  handoff_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, visit_id text NOT NULL REFERENCES visits,
  event_id text NOT NULL REFERENCES call_responses, reason_code text NOT NULL, reason text NOT NULL,
  priority text NOT NULL CHECK (priority IN ('urgent','normal')), blocks_visit boolean NOT NULL,
  status text NOT NULL DEFAULT 'open' CHECK (status IN ('open','resolved')),
  resolution text, resolution_event_id text UNIQUE REFERENCES call_responses(event_id),
  thread_id text, -- NULL for a visit that was never called
  created_at timestamptz NOT NULL DEFAULT now(), resolved_at timestamptz,
  UNIQUE (event_id, reason_code));

CREATE TABLE IF NOT EXISTS outbox (
  doc_id text PRIMARY KEY, collection text NOT NULL, document jsonb NOT NULL, sent_at timestamptz);

-- Seeding writes one row. Thread IDs are run_id:visit_id:attempt.
CREATE TABLE IF NOT EXISTS demo_run (run_id text PRIMARY KEY, service_date date NOT NULL);
