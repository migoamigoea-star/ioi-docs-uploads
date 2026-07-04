# File Contracts

## SharePoint Schema File

Required shape:

```json
{
  "formCode": "ITSSR",
  "department": "IT",
  "appType": "Canvas App",
  "primaryList": {
    "sharePointListName": "MainDB_IT",
    "powerAppsDataSourceName": "MainDB_IT"
  },
  "fields": [
    {
      "displayName": "Current Action",
      "internalName": "Current_x0020_Action",
      "powerFxName": "'Current Action'",
      "sharePointType": "Choice",
      "required": false,
      "patchPattern": "ChoiceSingle"
    }
  ]
}
```

Minimum field properties:
- `displayName`
- `internalName`
- `powerFxName`
- `sharePointType`
- `required`
- `patchPattern`

## Control Map File

Required shape:

```json
{
  "formCode": "ITSSR",
  "screen": "scrIT_ITSSR_New",
  "controls": [
    {
      "controlName": "txtITSSRTitle",
      "field": "Title",
      "property": "Text"
    }
  ]
}
```

Recommended optional control properties for screenshot-driven work:
- `visualRole`
- `section`
- `usesOffice365Users`
- `preferHtmlText`
- `screenshotLabel`
- `fontSize`

## Screenshot Replication Note

Recommended shape when screenshot-first replication is required:

```json
{
  "formCode": "ITSSR",
  "screen": "scrIT_ITSSR_Detail",
  "screenType": "Detail",
  "peoplePresentation": "Office365Users",
  "workflowPresentation": "HTMLText",
  "typography": {
    "pageTitle": 24,
    "sectionTitle": 18,
    "body": 14,
    "helper": 12
  }
}
```

## Power Fx Field Rules

Keep `metadata/powerfx/field-type-patterns.md` short and normative:
- Text
- Number
- DateTime
- Choice single
- Choice multi
- Boolean
- Person(User365 connector)
- Lookup
- Required rule

## Validation Report

Each report should capture:
- `FormCode`
- `Screen`
- `Property`
- `Data Source`
- field validation table
- delegation review
- screenshot parity notes when applicable
- final result
- 
