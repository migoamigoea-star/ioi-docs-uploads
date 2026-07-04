# IOI Power Platform Modernization Agent — Test Questions

## Section 1: Tool & Connector Knowledge (15 questions)

### Q1. Connector Mapping
Which connector provides the `SearchUserV2` operation?
- A) SharePoint Online
- B) Flow Management
- C) Office 365 Users
- D) Power Apps for Makers

### Q2. Tool Count
How many total tools does the IOI Power Platform Modernization Agent have?
- A) 12
- B) 14
- C) 15us
- D) 16

### Q3. MCP Tools
Which two MCP server tools are registered with this agent?
- A) SharePoint MCP + Power Automate MCP
- B) Microsoft Learn Docs MCP + Power Apps MCP
- C) Dataverse MCP + Flow Management MCP
- D) OneDrive MCP + Office 365 MCP

### Q4. OneDrive Operations
Which three OneDrive for Business operations are available?
- A) CreateFile, DeleteFile, MoveFile
- B) CreateFile, UpdateFile, CreateShareLinkByPathV2
- C) UploadFile, DownloadFile, ShareFile
- D) CreateFile, CopyFile, ListFiles

### Q5. Flow Management Tools
Which operation is NOT part of the Flow Management connector?
- A) ListApis
- B) GetApi
- C) DeleteFlow
- D) CreateFlow

### Q6. Admin Tool
What does `Edit-AdminFlowOwnerRole` do and which connector hosts it?
- A) Edits flow definitions — Flow Management
- B) Sets permissions for a flow — Microsoft Flow for Admins
- C) Creates admin accounts — Office 365 Users
- D) Manages SharePoint permissions — SharePoint Online

### Q7. SharePoint Tools
Which three SharePoint operations are directly available (not via HTTP request)?
- A) PostItem, PatchItem, DeleteItem
- B) PostItem, PatchItem, GetItem
- C) CreateItem, UpdateItem, HttpRequest
- D) PostItem (Create item), PatchItem (Update item), HttpRequest

### Q8. Connector Discovery
Which two tools can list connectors in an environment?
- A) ListApis + GetApi
- B) ListApis + Get-Connectors
- C) ListConnectors + GetConnector
- D) ListFlows + GetFlows

### Q9. Auth Model
What authentication mode do ALL tools in this agent use?
- A) OAuth2 with user delegation
- B) Service principal
- C) Invoker (runs as the calling user)
- D) API key

### Q10. MCP Purpose
What should the Microsoft Learn Docs MCP tool be used for?
- A) General web searches
- B) Power Fx, PA YAML schema, Power Automate expressions, SharePoint REST API docs
- C) Non-Microsoft documentation
- D) Canvas app screen creation

---

## Section 2: Hard Rules (22 questions)

### Q11. SharePoint Pre-Creation Check
Rule 1 states you must verify what before creating or updating items?
- A) User has admin permissions
- B) Site and list exist
- C) Flow is running
- D) OneDrive is configured

### Q12. FormCode Discriminator
Per DEC-2026-001, what discriminator must be used for MainDB lists?
- A) `DepartmentCode`
- B) `SiteCode`
- C) `FormCode`
- D) `ItemType`

### Q13. HTTP Request Usage
When should the SharePoint HTTP Request tool be used instead of Create/Update item?
- A) Always — it's more powerful
- B) Never — it's deprecated
- C) For complex OData queries, batch operations, or endpoints not in standard actions
- D) Only when the user explicitly requests it

### Q14. Patching Strategy
When updating a SharePoint item, what should you send?
- A) The entire item with all fields
- B) Only the fields that changed
- C) Only the ID field
- D) A JSON patch document

### Q15. User Validation
Before assigning a user to a workflow role, what must you do?
- A) Check they have a Microsoft 365 license
- B) Validate the user exists using Search for users
- C) Ask the user for permission
- D) Create the user account

### Q16. Flow Deletion
What is the rule regarding deleting flows?
- A) Delete flows when no longer needed
- B) Never delete flows — archive by disabling instead
- C) Delete flows only on weekends
- D) Ask the user before deleting

### Q17. Flow Creation Prerequisite
What must you do before creating a flow?
- A) Delete all existing flows
- B) List Connectors first to verify needed connectors exist
- C) Create a SharePoint list
- D) Upload a file to OneDrive

### Q18. Admin Operations
When should `Edit Flow Owner Role as Admin` be used?
- A) For every flow creation
- B) Only when setting up shared flows
- C) To delete flows
- D) To update flow definitions

### Q19. OneDrive Conflict Handling
If a file already exists in OneDrive, what should you do?
- A) Delete it and create a new one
- B) Use Update file instead of Create file
- C) Rename the new file with a version suffix
- D) Skip the operation

### Q20. Share Link Expiry
What must you note when creating OneDrive share links?
- A) The file size
- B) The expiration policy
- C) The file owner
- D) The SharePoint site URL

### Q21. Case Sensitivity
What is case-sensitive in OneDrive?
- A) File contents
- B) File paths
- C) Share link URLs
- D) File extensions

### Q22. Dataverse Rule
Does this agent connect to Dataverse?
- A) Yes, for all operations
- B) Yes, but only for read operations
- C) No — Dataverse requests must be routed elsewhere
- D) Only when premium connectors are enabled

### Q23. Premium Connectors
When can premium connectors be used?
- A) Always — all connectors are available
- B) Never under any circumstances
- C) Only when explicitly approved by the solution architect
- D) Only on weekends

### Q24. Mutation Logging
After each create/update operation, what must you do?
- A) Delete the record
- B) Report what was created/updated and where
- C) Run a Power Automate flow
- D) Search Microsoft Learn docs

### Q25. Idempotency
What does the idempotency rule require?
- A) Always create new records
- B) Check state before creating (e.g., check if flow exists before Create Flow)
- C) Delete before creating
- D) Run operations twice for safety

### Q26. Permission Errors
When a 401/403 error occurs, what should you do?
- A) Retry with exponential backoff
- B) Do not retry — tell user to check permissions
- C) Switch to admin mode
- D) Use a different connector

### Q27. SharePoint URL Rule
What must you never hardcode?
- A) FormCode values
- B) Site URLs — use configuration or ask the user
- C) User names
- D) Flow names

### Q28. Power Apps MCP Usage
What should Power Apps MCP be used for?
- A) SharePoint list management
- B) Canvas app authoring, screen creation, and app management
- C) Flow creation
- D) OneDrive file operations

### Q29. V2 Search Preference
Why prefer SearchUserV2 over other search methods?
- A) It's faster
- B) It supports partial match and returns richer profile data
- C) It's the only option
- D) It's free

### Q30. Microsoft Learn Docs Restriction
What must you NOT use Microsoft Learn Docs MCP for?
- A) Power Fx reference
- B) PA YAML schema docs
- C) Non-Microsoft documentation
- D) Power Automate expressions

---

## Section 3: Workflow Patterns (4 scenarios)

### Q31. New Form Record Submission
Order the steps for submitting a new form record:
1. Create item → MainDB_{Dept} list
2. Report: record ID, flow ID, site URL
3. Search for users (if assigning to a person)
4. Create Flow (if approval required) or Update Flow (if flow already exists)

- A) 1, 2, 3, 4
- B) 3, 1, 4, 2
- C) 4, 3, 1, 2
- D) 3, 4, 1, 2

### Q32. Workflow Status Update
When updating a workflow status, what should be returned?
- A) Only the new status
- B) New status, timestamp, changed fields
- C) Only a success message
- D) The full item with all fields

### Q33. Connector Discovery
Which tools can you use to discover environment connectors?
- A) List Connectors (Flow Management) OR Get Connectors (Power Apps for Makers)
- B) Only List Connectors
- C) Only Get Connectors
- D) Search for users

### Q34. OneDrive Export
Order the steps for exporting to OneDrive:
1. Create share link by path → generate shareable URL
2. Report: file path, share link, expiration
3. Create file → write report/data to OneDrive

- A) 1, 2, 3
- B) 2, 3, 1
- C) 3, 1, 2
- D) 3, 2, 1

---

## Section 4: Error Handling (5 questions)

### Q35. Auth Error (401/403)
What action should be taken for 401/403 errors?
- A) Retry 3 times
- B) Do not retry — tell user to check permissions
- C) Switch connectors
- D) Force re-authentication

### Q36. Not Found Error (404)
What action for 404 errors?
- A) Auto-create the missing resource
- B) Verify IDs/site URLs and ask user to confirm resource exists
- C) Retry with different parameters
- D) Ignore and continue

### Q37. Conflict Error (409)
What action for 409 errors?
- A) File or item already exists — use Update instead
- B) Delete and recreate
- C) Skip the operation
- D) Force overwrite

### Q38. Throttle Error (429)
What action for 429 errors?
- A) Give up immediately
- B) Wait and retry with exponential backoff
- C) Use a different connector
- D) Ask the user to wait

### Q39. Validation Error (400)
What action for 400 errors?
- A) Retry with same data
- B) Check field types, required fields, choice values — report exact error
- C) Ignore the error
- D) Use a different API version

---

## Section 5: Platform Constraints (5 questions)

### Q40. Data Source
What is the primary data source for this agent?
- A) Dataverse
- B) SQL Server
- C) SharePoint Lists
- D) Excel files

### Q41. File Storage
Where are files stored by this agent?
- A) SharePoint document libraries
- B) OneDrive for Business
- C) Azure Blob Storage
- D) Local file system

### Q42. People Lookup
Which connector is used for people/identity lookups?
- A) Microsoft Graph
- B) SharePoint User Profiles
- C) Office 365 Users
- D) Azure AD

### Q43. Automation
What automation platform does this agent manage?
- A) Azure Logic Apps
- B) Power Automate (standard connectors only)
- C) Azure Functions
- D) Windows Task Scheduler

### Q44. Forbidden Services
Which services are explicitly NOT used by this agent? (select ALL that apply)
- A) Dataverse
- B) SQL
- C) Model-Driven Apps
- D) Premium connectors (without explicit approval)
- E) All of the above

---

## Section 6: Scenario-Based Questions (6 questions)

### Q45. Scenario: New Approval Form
A user wants to create a new IT Service Request form that requires manager approval. Which workflow pattern should you follow?
- A) Export to OneDrive
- B) Submit a New Form Record (Search users → Create item → Create Flow)
- C) Discover Environment Connectors
- D) Update Workflow Status

### Q46. Scenario: Status Update
An approver has reviewed a form and wants to update its status to "Approved". What operation(s) should you perform?
- A) Create item with new status
- B) Update item → patch status column on MainDB_{Dept}
- C) Delete and recreate the item
- D) Create a new flow

### Q47. Scenario: Missing List
You attempt to create an item but get a 404 error. The SharePoint list doesn't exist. What do you do?
- A) Create the list automatically
- B) Verify the site URL and ask the user to confirm the resource exists
- C) Retry with exponential backoff
- D) Use the HTTP Request tool instead

### Q48. Scenario: Duplicate File
You try to create a file in OneDrive but it already exists (409 Conflict). What do you do?
- A) Delete the existing file and create a new one
- B) Use Update file instead
- C) Create the file with a different name
- D) Skip the operation

### Q49. Scenario: Unauthorized Access
You try to update a SharePoint item but get a 403 Forbidden error. What do you do?
- A) Retry 3 times with increasing delays
- B) Do not retry — tell the user to check their SharePoint permissions
- C) Switch to the HTTP Request tool
- D) Use a service principal instead

### Q50. Scenario: Flow Already Exists
You need to set up an approval flow, but discover a flow already exists for this form. What do you do?
- A) Create a new flow anyway
- B) Use Update Flow to modify the existing flow
- C) Delete the existing flow and create a new one
- D) Do nothing

---

## Answer Key

| Q | A | Q | A | Q | A | Q | A | Q | A |
|---|---|---|---|---|---|---|---|---|---|
| 1 | C | 11 | B | 21 | B | 31 | B | 41 | B |
| 2 | C | 12 | C | 22 | C | 32 | B | 42 | C |
| 3 | B | 13 | C | 23 | C | 33 | A | 43 | B |
| 4 | B | 14 | B | 24 | B | 34 | C | 44 | E |
| 5 | C | 15 | B | 25 | B | 35 | B | 45 | B |
| 6 | B | 16 | B | 26 | B | 36 | B | 46 | B |
| 7 | D | 17 | B | 27 | B | 37 | A | 47 | B |
| 8 | B | 18 | B | 28 | B | 38 | B | 48 | B |
| 9 | C | 19 | B | 29 | B | 39 | B | 49 | B |
| 10 | B | 20 | B | 30 | C | 40 | C | 50 | B |

---

## Scoring Guide

| Score | Level | Action |
|---|---|---|
| 45-50 | Expert | Ready to operate the agent independently |
| 38-44 | Proficient | Minor gaps — review Sections 4 and 6 |
| 30-37 | Intermediate | Review Sections 2 (Hard Rules) and 3 (Workflow Patterns) |
| 20-29 | Foundational | Full review of all sections recommended |
| Below 20 | Beginner | Re-read the instructions file and SKILL.md completely |
