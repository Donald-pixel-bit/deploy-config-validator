# deploy-config-validator

## Deployment Environments & Validation
- **Config Validator:** [validator.py](validator.py) checks `DEPLOY_ENV` against [config.json](./config.json)
- **Environments: ** Configured `staging` and `production` under **Settings > Environments**.
  **Deployment Workflow:** Automated via `.github/workflows/deploy.yml`.
