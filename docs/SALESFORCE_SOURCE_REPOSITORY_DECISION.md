# Salesforce Source Repository Decision

## Decision

Start with a single Salesforce DX source repository:

```text
jira-salesforce-source-starter-repo
```

## Reason

The uploaded Salesforce source contains a broad metadata export: Apex, triggers, LWC, Aura, objects, flows, layouts, permissions, profiles, reports, dashboards, Experience Cloud metadata, static resources, settings, and supporting org configuration. Many Salesforce metadata types are interdependent. Moving them into separate repos before verifying dependency boundaries can create deployment and ownership problems.

## Current source structure

```text
force-app/main/default/
```

This is the deployable SFDX source root.

## Future split approach

Use these files to determine where splits should occur later:

- `data/Salesforce_Metadata_Component_Inventory.csv`
- `data/Salesforce_Source_To_Repository_Summary.csv`
- `manifest/repository-domains/*.package.xml`
- `data/Jira_Repository_Base_Catalog_Updated_From_Source.csv`

Recommended future split order:

1. Quarantine/remove sample learning metadata if not part of the target implementation.
2. Separate reporting/dashboard packages if deployable independently.
3. Separate Experience Cloud metadata only after site dependencies are validated.
4. Separate integration and API metadata only after named credentials, remote site settings, external services, and Apex dependencies are verified.
5. Keep core objects, profiles, permissions, layouts, flows, and shared Apex together until package boundaries are known.

