# RDS Setup (PostgreSQL)

1) Create an RDS PostgreSQL instance (db.t3.micro is fine for demo)
2) Security Groups:
   - Inbound: allow ECS service SG on port 5432
3) Create database `qaops` and user with password
4) Set `DATABASE_URL` in ECS task def:
   `postgresql+psycopg2://<user>:<pass>@<endpoint>:5432/qaops`
5) (Optional) Run `sql/init.sql` and `sql/sample_data.sql` once via a bastion or psql from CI
