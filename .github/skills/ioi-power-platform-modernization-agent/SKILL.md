---
name: ioi-power-platform-modernization
description: >
  Automate SharePoint CRUD, user search, Power Automate flow lifecycle, OneDrive file
  operations, connector discovery, and Microsoft Learn documentation queries. This skill
  covers the full tool surface of the IOI Power Platform Modernization Copilot Studio agent.
  Use when: creating/updating SharePoint list items, searching for Office 365 users,
  creating or updating Power Automate flows, managing OneDrive files, listing Power Platform
  connectors, or searching Microsoft Learn docs for Power Platform topics.
---

# IOI Power Platform Modernization Agent — Skill Reference

Complete tool catalog for the IOI Power Platform Modernization Copilot Studio agent.

---

## Tool Catalog

### 1. SharePoint — Send HTTP Request

Executes any SharePoint REST API endpoint the invoker has access to.

- **Connector**: SharePoint Online (`shared_sharepointonline`)
- **Operation**: `HttpRequest`
- **Auth**: Invoker (runs as the calling user)
- **Caution**: Can execute any SharePoint REST API — use with care

**Typical use cases:**

- Query list items with complex OData filters
- Batch operations via `$batch` endpoint
- Access SharePoint endpoints not covered by standard actions

### 2. SharePoint — Create Item

Creates a new item in a SharePoint list.

- **Connector**: SharePoint Online (`shared_sharepointonline`)
- **Operation**: `PostItem`
- **Auth**: Invoker

**Typical use cases:**

- Submit new form records to MainDB_* lists
- Create child/extension list records
- Seed test data

### 3. SharePoint — Update Item

Updates an existing item in a SharePoint list.

- **Connector**: SharePoint Online (`shared_sharepointonline`)
- **Operation**: `PatchItem`
- **Auth**: Invoker

**Typical use cases:**

- Update workflow status
- Modify form field values
- Patch approval decisions

### 4. Office 365 Users — Search for Users

Retrieves user profiles matching a search term (V2).

- **Connector**: Office 365 Users (`shared_office365users`)
- **Operation**: `SearchUserV2`
- **Auth**: Invoker

**Typical use cases:**

- Look up approvers by name
- Resolve people-picker values
- Validate user existence before assignment

### 5. Flow Management — List Connectors

Lists all connectors available in the given environment (built-in + custom).

- **Connector**: Flow Management (`shared_flowmanagement`)
- **Operation**: `ListApis`
- **Auth**: Invoker

### 6. Flow Management — Get Connector

Gets details of a single connector.

- **Connector**: Flow Management (`shared_flowmanagement`)
- **Operation**: `GetApi`
- **Auth**: Invoker

### 7. Flow Management — Create Flow

Creates a new Power Automate cloud flow.

- **Connector**: Flow Management (`shared_flowmanagement`)
- **Operation**: `CreateFlow`
- **Auth**: Invoker

**Typical use cases:**

- Scaffold approval flows for new forms
- Create notification flows triggered by SharePoint list changes

### 8. Flow Management — Update Flow

Updates an existing Power Automate flow definition.

- **Connector**: Flow Management (`shared_flowmanagement`)
- **Operation**: `UpdateFlow`
- **Auth**: Invoker

**Typical use cases:**

- Modify flow trigger conditions
- Add or update flow actions
- Patch connection references

### 9. Microsoft Flow for Admins — Edit Flow Owner Role

Sets permissions for a flow (admin-level operation).

- **Connector**: Microsoft Flow for Admins (`shared_microsoftflowforadmins`)
- **Operation**: `Edit-AdminFlowOwnerRole`
- **Auth**: Invoker

### 10. Power Apps for Makers — Get Connectors

Returns a list of connectors available to the maker.

- **Connector**: Power Apps for Makers (`shared_powerappsforappmakers`)
- **Operation**: `Get-Connectors`
- **Auth**: Invoker

### 11. OneDrive for Business — Create File

Creates a new file in OneDrive.

- **Connector**: OneDrive for Business (`shared_onedriveforbusiness`)
- **Operation**: `CreateFile`
- **Auth**: Invoker

### 12. OneDrive for Business — Update File

Updates an existing file in OneDrive.

- **Connector**: OneDrive for Business (`shared_onedriveforbusiness`)
- **Operation**: `UpdateFile`
- **Auth**: Invoker

### 13. OneDrive for Business — Create Share Link by Path

Creates a shareable link for a file using its path.

- **Connector**: OneDrive for Business (`shared_onedriveforbusiness`)
- **Operation**: `CreateShareLinkByPathV2`
- **Auth**: Invoker

### 14. Microsoft Learn Docs MCP — Search

Searches Microsoft Learn documentation content.

- **Connector**: Microsoft Learn Docs MCP Server (`shared_microsoftlearndocsmcpserver`)
- **Operation**: `microsoft_docs_search`
- **Auth**: Invoker

**Typical use cases:**

- Look up Power Fx function reference
- Search for PA YAML schema documentation
- Find Power Automate expression reference

### 15. Microsoft Power Apps MCP Server

Power Apps canvas authoring and management via MCP protocol.

- **Connector**: Power Apps MCP Server
- **Auth**: Invoker

---

## Integration Patterns

### Pattern A: Form Record Lifecycle

```
1. Search for users → validate assignee
2. Create item → insert record into MainDB_*
3. Create Flow → scaffold approval flow
4. Update item → patch status after approval
```

### Pattern B: Flow Discovery & Update

```
1. List Connectors → discover available connectors
2. Get Connector → validate connector capabilities
3. Update Flow → modify flow definition
4. Edit Flow Owner Role as Admin → set permissions
```

### Pattern C: File Export & Share

```
1. Create file → export report to OneDrive
2. Create share link by path → generate shareable URL
3. Update file → refresh report data
```

### Pattern D: Documentation Lookup

```
1. Microsoft Learn Docs MCP → search for Power Fx function
2. Microsoft Learn Docs MCP → search for PA YAML schema
3. Microsoft Learn Docs MCP → search for Power Automate expressions
```

---

## Platform Constraints

| Constraint | Rule |
|---|---|
| Data source | SharePoint Lists only |
| People | Office 365 Users connector |
| Automation | Power Automate standard connectors |
| File storage | OneDrive for Business |
| Auth model | Invoker (runs as calling user) |
| Premium | No premium connectors unless explicitly approved |
| Dataverse | Not used |
| SQL | Not used |

---

## Error Handling

- SharePoint `404`: List or item not found — verify site URL and list name
- SharePoint `401/403`: Permission denied — invoker lacks access; do not retry
- Flow Management `404`: Flow not found — verify flow ID and environment
- OneDrive `409`: File conflict — file already exists; use Update file instead
- Office 365 Users `204`: No results — search term matched no users
