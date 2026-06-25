# Jira Salesforce Source Starter Repository

This repository is the first GitHub-ready Salesforce source base for the Jira/DBS-IDT workstream.

It was built from the exported Salesforce DX project and keeps the source in a single SFDX monorepo for the initial commit. The repo also includes Jira/GitKraken naming files so developer work can be linked back to Jira tickets.

## What is included

- Salesforce source under `force-app/main/default`
- SFDX project configuration: `sfdx-project.json`, `.forceignore`, `package.json`, `config/`, and `manifest/`
- Jira/GitKraken branch, commit, and PR naming rules
- Component inventory and source-to-repository mapping data
- Domain package manifests under `manifest/repository-domains/`
- GitHub PR template and validation workflow for Jira issue keys

## Source inventory snapshot

- Retrieved Salesforce source files: **5,850**
- Component-level inventory rows: **2,033**
- Metadata folders found: **81**
- Suggested domain repositories with source evidence: **7**

## Recommended first workflow

1. Create the GitHub repository.
2. Push this starter repo to `main`.
3. In GitKraken, connect the GitHub repo and Jira integration.
4. Pick a Jira ticket from `data/Jira_Ticket_To_Source_Repository_Map.csv`.
5. Create a branch using the provided naming convention.
6. Keep the Jira key in the branch name, commit messages, and PR title.

Example:

```text
feature/DTB-715-configure-build-sprint-scope-capability
DTB-715: update Salesforce metadata for sprint scope capability
DTB-715 - Configure build sprint scope capability
```

## Why this is one repo first

Salesforce metadata dependencies cross object, flow, Apex, layout, profile, permission, and Experience Cloud boundaries. Splitting too early can break deploys. This starter keeps the source together while still giving you domain-level mapping files for future repo/package separation.

## Files to review first

- `docs/JIRA_GITKRAKEN_WORKFLOW.md`
- `docs/SALESFORCE_SOURCE_REPOSITORY_DECISION.md`
- `data/Jira_Ticket_To_Source_Repository_Map.csv`
- `data/Salesforce_Metadata_Component_Inventory.csv`
- `data/Jira_Repository_Base_Catalog_Updated_From_Source.csv`

