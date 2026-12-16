# HeistBoard

**Rob it. Fix it. Prove it.**

A task board for a fictional heist crew. I build it with deliberate flaws, exploit
them, fix them, and prove the same attacks now fail.

> **For learning only.** Never deploy this or expose it to a network.
> Read [RULES_OF_ENGAGEMENT.md](RULES_OF_ENGAGEMENT.md) first.

## Run it

Requires Docker with Compose.

```bash
cp .env.example .env                # then set POSTGRES_PASSWORD
docker compose up --build -d
curl http://127.0.0.1:5000/health   # {"status":"ok"}
```

Run the tests with `docker compose run --build --rm test`, and stop with `docker compose down`.

## Layout

| Path | Purpose |
|---|---|
| `app/routes` | HTTP only: parse, call a service, respond |
| `app/services` | Business rules and authorisation |
| `app/data` | The only place SQL is allowed |
| `app/security` | Authentication, validation, audit |
| `exploits` | One script per attack |
| `tests/security` | One test per security requirement |
| `infra`, `policies` | Terraform and policy as code |
| `docs` | Requirements, threat model, decisions |

## Progress

- [x] Day 1: foundation and rules of engagement
- [ ] Week 1: plan it, build it badly, rob it
- [ ] Week 2: fix it
- [ ] Week 3: automate it and prove it
