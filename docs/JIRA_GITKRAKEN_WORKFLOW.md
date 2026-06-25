# Jira + GitKraken Developer Workflow

## Naming rule

Every branch, commit, and pull request must include the Jira issue key.

```text
Branch: feature/DTB-715-configure-build-sprint-scope-capability
Commit: DTB-715: update Salesforce metadata for sprint scope capability
Pull request: DTB-715 - Configure build sprint scope capability
```

## Branch types

| Work type | Branch prefix |
|---|---|
| New build | `feature/` |
| Bug fix | `bugfix/` |
| Hotfix | `hotfix/` |
| Chore/config | `chore/` |
| Documentation | `docs/` |
| Release prep | `release/` |

## Developer steps

1. Open the Jira ticket.
2. Use `data/Jira_Ticket_To_Source_Repository_Map.csv` to confirm the suggested source area.
3. Create the Git branch in GitKraken using the branch name from the CSV.
4. Make changes under `force-app/main/default`.
5. Commit using the Jira key prefix.
6. Open a PR using the Jira key in the title.
7. Link validation evidence in the PR and Jira comments.

## Example Git commands

```bash
git checkout main
git pull
git checkout -b feature/DTB-715-configure-build-sprint-scope-capability
git add force-app/main/default
git commit -m "DTB-715: update Salesforce metadata for sprint scope capability"
git push -u origin feature/DTB-715-configure-build-sprint-scope-capability
```

