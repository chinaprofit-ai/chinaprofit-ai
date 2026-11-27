create extension if not exists pgcrypto;

create table profiles (
  id uuid primary key references auth.users(id),
  display_name text,
  created_at timestamptz default now()
);

create table products (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users(id),
  name text not null,
  sku text,
  created_at timestamptz default now()
);

create table calculations (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users(id),
  inputs jsonb default '{}'::jsonb,
  results jsonb default '{}'::jsonb,
  created_at timestamptz default now()
);

alter table profiles enable row level security;
alter table products enable row level security;
alter table calculations enable row level security;

create policy "Own profile"
on profiles for all
using (auth.uid() = id)
with check (auth.uid() = id);

create policy "Own products"
on products for all
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

create policy "Own calculations"
on calculations for all
using (auth.uid() = user_id)
with check (auth.uid() = user_id);
