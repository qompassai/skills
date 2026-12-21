# Azure Resource Graph Queries for Diagnostics

Azure Resource Graph (ARG) enables fast, cross-subscription resource querying using KQL via `az graph query`. Use it to check resource health, find degraded resources, and correlate incidents.

## How to Query

Use the `extension_cli_generate` MCP tool to generate `az graph query` commands:

```yaml
mcp_azure_mcp_extension_cli_generate
  intent: "query Azure Resource Graph to <describe what you want to diagnose>"
  cli-type: "az"
```

Or construct directly:

```bash
az graph query -q "<KQL>" --query "data[].{name:name, type:type}" -o table
```

> ⚠️ **Prerequisite:** `az extension add --name resource-graph`

## Key Tables

| Table | Contains |
|-------|----------|
| `Resources` | All ARM resources (name, type, location, properties, tags) |
| `HealthResources` | Resource health availability status |
| `ServiceHealthResources` | Azure service health events and incidents |
| `ResourceContainers` | Subscriptions, resource groups, management groups |

## Diagnostics Query Patterns

**Check resource health status across resources:**

```kql
HealthResources
| where type =~ 'microsoft.resourcehealth/availabilitystatuses'
| project name, availabilityState=properties.availabilityState, reasonType=properties.reasonType
```

**Find resources in unhealthy or degraded state:**

```kql
HealthResources
| where type =~ 'microsoft.resourcehealth/availabilitystatuses'
| where properties.availabilityState != 'Available'
| project name, state=properties.availabilityState, reason=properties.reasonType, summary=properties.summary
```

**Query active service health incidents:**

```kql
ServiceHealthResources
| where type =~ 'microsoft.resourcehealth/events'
| where properties.Status == 'Active'
| project name, title=properties.Title, impact=properties.Impact, status=properties.Status
```

**Find resources by provisioning state (failed/stuck deployments):**

```kql
Resources
| where properties.provisioningState != 'Succeeded'
| project name, type, resourceGroup, provisioningState=properties.provisioningState
```

**Find App Services in stopped or error state:**

```kql
Resources
| where type =~ 'microsoft.web/sites'
| where properties.state != 'Running'
| project name, state=properties.state, resourceGroup, location
```

**Find Container Apps with provisioning issues:**

```kql
Resources
| where type =~ 'microsoft.app/containerapps'
| where properties.provisioningState != 'Succeeded'
| project name, provisioningState=properties.provisioningState, resourceGroup
```

## Tips

- Use `=~` for case-insensitive type matching (resource types are lowercase)
- Navigate properties with `properties.fieldName`
- Use `--first N` to limit result count
- Use `--subscriptions` to scope to specific subscriptions
- Combine ARG health data with Azure Monitor metrics for full picture
- Check `HealthResources` before deep-diving into application logs

## Discovery and inventory (folded from azure-resource-lookup)

Beyond diagnostics, ARG is the project's fallback route for building a resource inventory: listing what exists across subscriptions and resource groups, surfacing resources nothing is using, and finding resources that fall outside tenant governance. The patterns below are discovery only — they feed a review or a verification pass; they change nothing.

### Route to a dedicated tool first

For a single resource type, check whether a dedicated Azure MCP list tool covers that type, and use it when it does — dedicated tools return the type's own shape and current state. ARG is the fallback for types with no dedicated list tool. The standing example is App Service / Web Apps (`microsoft.web/sites`), which has no dedicated MCP `list` command, so web-app inventories go through ARG. Container Apps are likewise an ARG case. Where a dedicated tool only partially covers a type (for example, vault contents without vault listing), use ARG for the listing part and the dedicated tool for the detail part.

### Orphaned-resource discovery

Orphaned resources are allocated but attached to nothing — they cost money, widen the surface a tenant audit has to account for, and usually mark a teardown that did not finish. The three standing patterns:

**Unattached managed disks:**

```kql
Resources
| where type =~ 'microsoft.compute/disks'
| where isnull(properties.managedBy) or properties.managedBy == ''
| project name, resourceGroup, location, diskSizeGB=properties.diskSizeGB, sku=sku.name
```

**Unused network interfaces (attached to no VM):**

```kql
Resources
| where type =~ 'microsoft.network/networkinterfaces'
| where isnull(properties.virtualMachine)
| project name, resourceGroup, location
```

**Idle public IP addresses (bound to no IP configuration or NAT gateway):**

```kql
Resources
| where type =~ 'microsoft.network/publicipaddresses'
| where isnull(properties.ipConfiguration) and isnull(properties.natGateway)
| project name, resourceGroup, location, ipAddress=properties.ipAddress
```

### Missing-tag discovery

Tenant governance passes need the inverse inventory: resources that lack a tag the tenant requires. Substitute the required tag's name for `<tag-name>`:

```kql
Resources
| where isnull(tags['<tag-name>']) or tags['<tag-name>'] == ''
| project name, type, resourceGroup, location
| order by type asc
```

Run this per required tag, and treat the output as a governance finding list for the tenant's owner to disposition — not as a list to remediate from ARG itself.

### Scoping and shaping discipline

- Bound every cross-subscription run before running it: scope with `--subscriptions` to the subscriptions in scope, and cap result sets with `--first N` rather than pulling a whole tenant by default.
- Shape output with the JMESPath `--query` argument (for example `--query "data[].{name:name, type:type, rg:resourceGroup}"`) so the working record carries the fields the pass needs, not the full resource documents.
- ARG data is slightly delayed. Never cite an ARG result as real-time state, and never use it for live monitoring; confirm anything time-critical through the resource's own dedicated tool or Azure Monitor.

### Consumer note

This discovery pass is the inventory input to  compliance-azure-verify-baseline's tenant verification: run the inventory (including the orphaned-resource and missing-tag patterns) first, and hand its scoped output to that verification as the population to check the baseline against.

### Binding rules (project hardening)

- **(a) Generated commands are reviewed before execution.** A command produced by `extension_cli_generate` is shown to the operator and reviewed before it runs — a tool-generated command is never auto-run against a credentialed tenant.
- **(b) Inventory output stays in the working record.** Cross-subscription inventory output is sensitive infrastructure disclosure (names, types, resource groups, tags for everything an identity can see). Keep it in the working record for the pass; never paste it into shared or public logs.
- **(c) Read-only only.** No mutations through ARG, ever. ARG lists and finds; changes, if any are warranted, go through the resource's own route under their own gates.
- **(d) No mandatory routing.** No prompt class is required to route through this discovery pass; it is used when an inventory, orphan, or tag question is actually asked, not pulled in by a trigger phrase.

> Provenance: patterns adapted 2026-12-20 from microsoft/azure-skills `azure-resource-lookup` (MIT, © Microsoft) under that licence; project hardening added.
