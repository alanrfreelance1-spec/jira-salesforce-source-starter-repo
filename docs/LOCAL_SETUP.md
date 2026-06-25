# Local Setup

## Prerequisites

- VS Code
- Salesforce CLI
- Salesforce Extension Pack
- Git
- GitKraken Desktop
- GitHub repository access

## Verify Salesforce CLI

```bash
sf --version
sf org list
```

## Authorize the org

```bash
sf org login web --alias independent-dev-ed --set-default --instance-url https://independent-13f-dev-ed.develop.my.salesforce.com
```

## Set default org

```bash
sf config set target-org=independent-dev-ed
```

## Retrieve latest source later

```bash
sf project retrieve start --target-org independent-dev-ed --manifest manifest/package.xml --wait 60
```

## Deploy later

```bash
sf project deploy start --target-org independent-dev-ed --source-dir force-app --wait 60
```

