# Publish this portfolio to GitHub

1. Create a new **public** GitHub repository, for example `erp-crm-database-migration-portfolio`.
2. Do not upload real credentials, private data, database backups, generated CSVs, or PBIX files unless you intentionally review them first.
3. Extract this folder locally.
4. Open PowerShell in the project folder.
5. Run:

```bash
git init
git add .
git commit -m "Add ERP CRM database migration portfolio"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/erp-crm-database-migration-portfolio.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

Add sanitized screenshots under `docs/evidence/` and update the validation checklist as each stage is completed.
