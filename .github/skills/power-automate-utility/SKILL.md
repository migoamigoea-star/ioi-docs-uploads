---
name: power-automate-utility
description: |
  Power Automate and Azure Logic Apps expression functions reference. Use this skill when working with
  Logic Apps or Power Automate workflow expressions, including string, collection, math, date, URI,
  manipulation, and logical functions.
user-invocable: true
---

# Power Automate &amp; Azure Logic Apps Expression Functions Reference

Complete reference for expression functions in Azure Logic Apps and Power Automate workflow expressions.

## Expression Syntax

- Functions in expressions: `@{functionName(parameter)}`
- Nested functions: `@{outerFunction(innerFunction(parameter))}`
- Property access: `@{functionName(parameter).propertyName}`
- Interpolated format (inline with text): `text @{functionName(parameter)} text`
- Parameters are evaluated left to right
- A `?` after a parameter means it is optional

---

## String Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `chunk` | `chunk('&lt;text&gt;', &lt;length&gt;)` | Split a string into chunks of equal length |
| `concat` | `concat('&lt;text1&gt;', '&lt;text2&gt;', ...)` | Combine two or more strings. Max result: 104,857,600 chars |
| `endsWith` | `endsWith('&lt;text&gt;', '&lt;searchText&gt;')` | Check if string ends with substring (case-insensitive) |
| `formatNumber` | `formatNumber(&lt;number&gt;, '&lt;format&gt;', '&lt;locale&gt;'?)` | Format a number as a string |
| `guid` | `guid('&lt;format&gt;'?)` | Generate a GUID. Formats: "N", "D" (default), "B", "P", "X" |
| `indexOf` | `indexOf('&lt;text&gt;', '&lt;searchText&gt;')` | Return starting position of substring (case-insensitive, 0-based). Returns -1 if not found |
| `isFloat` | `isFloat('&lt;string&gt;', '&lt;locale&gt;'?)` | Check if string is a floating-point number |
| `isInt` | `isInt('&lt;string&gt;')` | Check if string is an integer |
| `lastIndexOf` | `lastIndexOf('&lt;text&gt;', '&lt;searchText&gt;')` | Return position of last occurrence of substring (case-insensitive, 0-based) |
| `length` | `length('&lt;collection&gt;')` | Return number of items in string or array |
| `nthIndexOf` | `nthIndexOf('&lt;text&gt;', '&lt;searchText&gt;', &lt;occurrence&gt;)` | Return position of nth occurrence of substring. Negative occurrence searches from end |
| `replace` | `replace('&lt;text&gt;', '&lt;oldText&gt;', '&lt;newText&gt;')` | Replace substring (case-sensitive) |
| `slice` | `slice('&lt;text&gt;', &lt;startIndex&gt;, &lt;endIndex&gt;?)` | Return substring by start/end position. Supports negative indices |
| `split` | `split('&lt;text&gt;', '&lt;delimiter&gt;')` | Split string into array by delimiter |
| `startsWith` | `startsWith('&lt;text&gt;', '&lt;searchText&gt;')` | Check if string starts with substring (case-insensitive) |
| `substring` | `substring('&lt;text&gt;', &lt;startIndex&gt;, &lt;length&gt;?)` | Return characters from specified position (0-based). startIndex + length must be &lt;= string length |
| `toLower` | `toLower('&lt;text&gt;')` | Convert to lowercase |
| `toUpper` | `toUpper('&lt;text&gt;')` | Convert to uppercase |
| `trim` | `trim('&lt;text&gt;')` | Remove leading and trailing whitespace |

---

## Collection Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `chunk` | `chunk([&lt;collection&gt;], &lt;length&gt;)` | Split array into chunks of equal length |
| `contains` | `contains('&lt;collection&gt;', '&lt;value&gt;')` | Check if collection has specific item (case-sensitive) |
| `empty` | `empty('&lt;collection&gt;')` | Check if collection is empty |
| `first` | `first('&lt;collection&gt;')` | Return first item |
| `intersection` | `intersection([&lt;coll1&gt;], [&lt;coll2&gt;], ...)` | Return only common items across collections |
| `item` | `item()` | Return current item in a repeating action over an array |
| `join` | `join([&lt;collection&gt;], '&lt;delimiter&gt;')` | Join array items with delimiter. Max result: 104,857,600 chars |
| `last` | `last('&lt;collection&gt;')` | Return last item |
| `length` | `length([&lt;collection&gt;])` | Return number of items |
| `reverse` | `reverse([&lt;collection&gt;])` | Reverse order of items |
| `skip` | `skip([&lt;collection&gt;], &lt;count&gt;)` | Remove items from front, return rest |
| `sort` | `sort([&lt;collection&gt;], '&lt;sortBy&gt;'?)` | Sort items. Optional key for object sorting |
| `take` | `take('&lt;collection&gt;', &lt;count&gt;)` | Return items from front |
| `union` | `union([&lt;coll1&gt;], [&lt;coll2&gt;], ...)` | Return all items from all collections (no duplicates) |

---

## Logical Comparison Functions

> **Note**: Null values are converted to empty string (`""`) in comparisons.

| Function | Signature | Description |
|----------|-----------|-------------|
| `and` | `and(&lt;expr1&gt;, &lt;expr2&gt;, ...)` | True if all expressions are true |
| `equals` | `equals(&lt;object1&gt;, &lt;object2&gt;)` | True if both values are equivalent |
| `greater` | `greater(&lt;value&gt;, &lt;compareTo&gt;)` | True if first &gt; second |
| `greaterOrEquals` | `greaterOrEquals(&lt;value&gt;, &lt;compareTo&gt;)` | True if first &gt;= second |
| `if` | `if(&lt;expression&gt;, &lt;valueIfTrue&gt;, &lt;valueIfFalse&gt;)` | Return value based on boolean expression |
| `less` | `less(&lt;value&gt;, &lt;compareTo&gt;)` | True if first &lt; second |
| `lessOrEquals` | `lessOrEquals(&lt;value&gt;, &lt;compareTo&gt;)` | True if first &lt;= second |
| `not` | `not(&lt;expression&gt;)` | True if expression is false |
| `or` | `or(&lt;expr1&gt;, &lt;expr2&gt;, ...)` | True if at least one expression is true |

---

## Conversion Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `array` | `array('&lt;value&gt;')` | Return array from single input |
| `base64` | `base64('&lt;value&gt;')` | Return base64-encoded string |
| `base64ToBinary` | `base64ToBinary('&lt;value&gt;')` | Return binary from base64 string |
| `base64ToString` | `base64ToString('&lt;value&gt;')` | Decode base64 string |
| `binary` | `binary('&lt;value&gt;')` | Return base64-encoded binary of string |
| `bool` | `bool(&lt;value&gt;)` | Return boolean version of value |
| `createArray` | `createArray('&lt;obj1&gt;', '&lt;obj2&gt;', ...)` | Return array from multiple inputs |
| `dataUri` | `dataUri('&lt;value&gt;')` | Return data URI for string |
| `dataUriToBinary` | `dataUriToBinary('&lt;value&gt;')` | Return binary from data URI |
| `dataUriToString` | `dataUriToString('&lt;value&gt;')` | Return string from data URI |
| `decimal` | `decimal('&lt;value&gt;')` | Return decimal number from string. Wrap with `string()` to preserve precision |
| `decodeBase64` | `decodeBase64('&lt;value&gt;')` | **Deprecated** — use `base64ToString()` |
| `decodeDataUri` | `decodeDataUri('&lt;value&gt;')` | Return binary from data URI. Prefer `dataUriToBinary()` |
| `decodeUriComponent` | `decodeUriComponent('&lt;value&gt;')` | Decode escape characters in string |
| `encodeUriComponent` | `encodeUriComponent('&lt;value&gt;')` | Encode URL-unsafe characters. Prefer `uriComponent()` |
| `float` | `float('&lt;value&gt;', '&lt;locale&gt;'?)` | Convert string to float. Supports locale-specific formats |
| `int` | `int('&lt;value&gt;')` | Convert string to integer |
| `json` | `json('&lt;value&gt;')` | Convert string or XML to JSON |
| `string` | `string(&lt;value&gt;)` | Convert value to string. Null becomes empty string (`""`) |
| `uriComponent` | `uriComponent('&lt;value&gt;')` | URI-encode a string |
| `uriComponentToBinary` | `uriComponentToBinary('&lt;value&gt;')` | Return binary from URI-encoded string |
| `uriComponentToString` | `uriComponentToString('&lt;value&gt;')` | Decode URI-encoded string |
| `xml` | `xml('&lt;value&gt;')` | Convert string/JSON to XML. JSON must have single root property |

---

## Math Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `add` | `add(&lt;summand1&gt;, &lt;summand2&gt;)` | Add two numbers |
| `div` | `div(&lt;dividend&gt;, &lt;divisor&gt;)` | Divide two numbers (integer division when both integers). Divisor cannot be 0 |
| `max` | `max(&lt;num1&gt;, &lt;num2&gt;, ...)` or `max([&lt;array&gt;])` | Return highest value |
| `min` | `min(&lt;num1&gt;, &lt;num2&gt;, ...)` or `min([&lt;array&gt;])` | Return lowest value |
| `mod` | `mod(&lt;dividend&gt;, &lt;divisor&gt;)` | Return remainder. Result sign matches dividend |
| `mul` | `mul(&lt;multiplicand1&gt;, &lt;multiplicand2&gt;)` | Multiply two numbers |
| `rand` | `rand(&lt;minValue&gt;, &lt;maxValue&gt;)` | Random integer, inclusive at start, exclusive at end |
| `range` | `range(&lt;startIndex&gt;, &lt;count&gt;)` | Return integer array. Count must be &lt;= 100,000 |
| `sub` | `sub(&lt;minuend&gt;, &lt;subtrahend&gt;)` | Subtract second from first |

---

## Date and Time Functions

> Default timestamp format: `"o"` (yyyy-MM-ddTHH:mm:ss.fffffffK) — ISO 8601.
> Time unit values: `"Second"`, `"Minute"`, `"Hour"`, `"Day"`, `"Week"`, `"Month"`, `"Year"`.

| Function | Signature | Description |
|----------|-----------|-------------|
| `addDays` | `addDays('&lt;timestamp&gt;', &lt;days&gt;, '&lt;format&gt;'?)` | Add days to timestamp |
| `addHours` | `addHours('&lt;timestamp&gt;', &lt;hours&gt;, '&lt;format&gt;'?)` | Add hours to timestamp |
| `addMinutes` | `addMinutes('&lt;timestamp&gt;', &lt;minutes&gt;, '&lt;format&gt;'?)` | Add minutes to timestamp |
| `addSeconds` | `addSeconds('&lt;timestamp&gt;', &lt;seconds&gt;, '&lt;format&gt;'?)` | Add seconds to timestamp |
| `addToTime` | `addToTime('&lt;timestamp&gt;', &lt;interval&gt;, '&lt;timeUnit&gt;', '&lt;format&gt;'?)` | Add time units to timestamp |
| `convertFromUtc` | `convertFromUtc('&lt;timestamp&gt;', '&lt;destTimeZone&gt;', '&lt;format&gt;'?)` | Convert from UTC to target time zone |
| `convertTimeZone` | `convertTimeZone('&lt;timestamp&gt;', '&lt;sourceTimeZone&gt;', '&lt;destTimeZone&gt;', '&lt;format&gt;'?)` | Convert between time zones |
| `convertToUtc` | `convertToUtc('&lt;timestamp&gt;', '&lt;sourceTimeZone&gt;', '&lt;format&gt;'?)` | Convert to UTC |
| `dateDifference` | `dateDifference('&lt;startDate&gt;', '&lt;endDate&gt;')` | Return difference as timespan string |
| `dayOfMonth` | `dayOfMonth('&lt;timestamp&gt;')` | Return day of month (integer) |
| `dayOfWeek` | `dayOfWeek('&lt;timestamp&gt;')` | Return day of week (0=Sunday, 1=Monday, ...) |
| `dayOfYear` | `dayOfYear('&lt;timestamp&gt;')` | Return day of year (integer) |
| `formatDateTime` | `formatDateTime('&lt;timestamp&gt;', '&lt;format&gt;'?, '&lt;locale&gt;'?)` | Format a timestamp |
| `getFutureTime` | `getFutureTime(&lt;interval&gt;, '&lt;timeUnit&gt;', '&lt;format&gt;'?)` | Current timestamp + time units |
| `getPastTime` | `getPastTime(&lt;interval&gt;, '&lt;timeUnit&gt;', '&lt;format&gt;'?)` | Current timestamp - time units |
| `parseDateTime` | `parseDateTime('&lt;timestamp&gt;', '&lt;locale&gt;'?, '&lt;format&gt;'?)` | Parse timestamp string to ISO 8601 |
| `startOfDay` | `startOfDay('&lt;timestamp&gt;', '&lt;format&gt;'?)` | Return start of day |
| `startOfHour` | `startOfHour('&lt;timestamp&gt;', '&lt;format&gt;'?)` | Return start of hour |
| `startOfMonth` | `startOfMonth('&lt;timestamp&gt;', '&lt;format&gt;'?)` | Return start of month |
| `subtractFromTime` | `subtractFromTime('&lt;timestamp&gt;', &lt;interval&gt;, '&lt;timeUnit&gt;', '&lt;format&gt;'?)` | Subtract time units from timestamp |
| `ticks` | `ticks('&lt;timestamp&gt;')` | Return ticks (100-nanosecond intervals since 0001-01-01) |
| `utcNow` | `utcNow('&lt;format&gt;'?)` | Return current UTC timestamp |

---

## Workflow Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `action` | `action()` | Return current action's output at runtime |
| `actions` | `actions('&lt;actionName&gt;')` | Return named action's output at runtime |
| `body` | `body('&lt;actionName&gt;')` | Return action's body output. Shorthand for `actions('&lt;actionName&gt;').outputs.body` |
| `formDataMultiValues` | `formDataMultiValues('&lt;actionName&gt;', '&lt;key&gt;')` | Return array of values matching key in form-data output |
| `formDataValue` | `formDataValue('&lt;actionName&gt;', '&lt;key&gt;')` | Return single value matching key in form-data output |
| `item` | `item()` | Current item in repeating action over array |
| `items` | `items('&lt;loopName&gt;')` | Current item from each cycle in for-each loop |
| `iterationIndexes` | `iterationIndexes('&lt;loopName&gt;')` | Index value for current iteration in Until loop |
| `listCallbackUrl` | `listCallbackUrl()` | Return callback URL for trigger/action (HttpWebhook and ApiConnectionWebhook only) |
| `multipartBody` | `multipartBody('&lt;actionName&gt;', &lt;index&gt;)` | Return body for specific part in multipart output |
| `outputs` | `outputs('&lt;actionName&gt;')` | Return action's output at runtime |
| `parameters` | `parameters('&lt;parameterName&gt;')` | Return value for workflow parameter |
| `result` | `result('&lt;scopedActionName&gt;')` | Return results from top-level actions in scoped action (For_each, Until, Scope) |
| `trigger` | `trigger()` | Return trigger output at runtime |
| `triggerBody` | `triggerBody()` | Return trigger's body output. Shorthand for `trigger().outputs.body` |
| `triggerFormDataMultiValues` | `triggerFormDataMultiValues('&lt;key&gt;')` | Return array of values matching key in trigger form-data |
| `triggerFormDataValue` | `triggerFormDataValue('&lt;key&gt;')` | Return single value matching key in trigger form-data |
| `triggerMultipartBody` | `triggerMultipartBody(&lt;index&gt;)` | Return body for specific part in trigger multipart output |
| `triggerOutputs` | `triggerOutputs()` | Return trigger output. Shorthand for `trigger().outputs` |
| `variables` | `variables('&lt;variableName&gt;')` | Return value of specified variable |
| `workflow` | `workflow().&lt;property&gt;` | Return workflow details. Properties: name, type, id, location, run, tags |

---

## URI Parsing Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `uriHost` | `uriHost('&lt;uri&gt;')` | Return host value |
| `uriPath` | `uriPath('&lt;uri&gt;')` | Return path value |
| `uriPathAndQuery` | `uriPathAndQuery('&lt;uri&gt;')` | Return path and query values |
| `uriPort` | `uriPort('&lt;uri&gt;')` | Return port value |
| `uriQuery` | `uriQuery('&lt;uri&gt;')` | Return query value |
| `uriScheme` | `uriScheme('&lt;uri&gt;')` | Return scheme value |

---

## JSON &amp; XML Manipulation Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `addProperty` | `addProperty(&lt;object&gt;, '&lt;property&gt;', &lt;value&gt;)` | Add property to JSON object. Fails if property exists |
| `coalesce` | `coalesce(&lt;obj1&gt;, &lt;obj2&gt;, ...)` | Return first non-null value |
| `removeProperty` | `removeProperty(&lt;object&gt;, '&lt;property&gt;')` | Remove property from JSON object |
| `setProperty` | `setProperty(&lt;object&gt;, '&lt;property&gt;', &lt;value&gt;)` | Set property value on JSON object |
| `xpath` | `xpath('&lt;xml&gt;', '&lt;xpath&gt;')` | Find XML nodes/values matching XPath expression |

---

## Key Behaviors

- **Case sensitivity**: `contains`, `replace` are case-sensitive. `indexOf`, `lastIndexOf`, `startsWith`, `endsWith` are case-insensitive.
- **Null handling**: In logical comparisons, null values become empty strings (`""`). `string(null)` returns `""`.
- **Base64**: Azure Logic Apps auto-performs base64 encoding/decoding — manual conversion usually unnecessary.
- **`div()` behavior**: Integer division when both operands are integers; float result if either operand is float.
- **`mod()` sign**: Result sign matches the dividend sign.
- **Time zones**: Use Windows time zone names (e.g., `"Pacific Standard Time"`).
- **Format strings**: Use .NET format specifiers for dates and numbers.

---

## Common Expression Recipes

Practical copy-paste patterns for everyday Power Automate &amp; Logic Apps scenarios.

### Date &amp; Time Recipes

| Use Case | Expression |
|----------|-----------|
| Current date (ISO 8601) | `utcNow()` |
| Current date as `yyyy-MM-dd` | `formatDateTime(utcNow(), 'yyyy-MM-dd')` |
| Current date/time friendly | `formatDateTime(utcNow(), 'dd MMM yyyy, hh:mm tt')` |
| Today at midnight | `startOfDay(utcNow(), 'yyyy-MM-ddTHH:mm:ssZ')` |
| 7 days from now | `addDays(utcNow(), 7)` |
| 30 days ago | `addDays(utcNow(), -30)` |
| First day of current month | `startOfMonth(utcNow(), 'yyyy-MM-dd')` |
| Age in days from a date | `div(sub(ticks(utcNow()), ticks('&lt;date&gt;')), 864000000000)` |
| Format for email subject (e.g. "04 Jul 2026") | `formatDateTime(utcNow(), 'dd MMM yyyy')` |
| Singapore time from UTC | `convertFromUtc(utcNow(), 'Singapore Standard Time', 'dd MMM yyyy, hh:mm tt')` |
| SharePoint-friendly ISO date | `formatDateTime(utcNow(), 'yyyy-MM-ddTHH:mm:ssZ')` |

### SharePoint Trigger Body Parsing

| Use Case | Expression |
|----------|-----------|
| Get changed item ID | `triggerBody()?['ID']` |
| Get changed item title | `triggerBody()?['Title']` |
| Get status column value | `triggerBody()?['Status']` or `triggerBody()?['Status']?['Value']` |
| Get person field email | `triggerBody()?['AssignedTo']?['Email']` |
| Get person field display name | `triggerBody()?['AssignedTo']?['DisplayName']` |
| Get choice field value | `triggerBody()?['FormType']?['Value']` |
| Get multi-choice values | `join(triggerBody()?['Categories']?['Value'], ', ')` |
| Check if field changed (null-safe) | `if(equals(triggerBody()?['Status'], null), 'No change', triggerBody()?['Status']?['Value'])` |

### Null-Safe Access Patterns

| Use Case | Expression |
|----------|-----------|
| Safe property access | `body('Get_item')?['Title']` |
| Default value on null | `coalesce(triggerBody()?['Status']?['Value'], 'Pending')` |
| Empty string on null | `coalesce(triggerBody()?['Remarks'], '')` |
| Null check before use | `if(equals(triggerBody()?['Approver'], null), 'Not assigned', triggerBody()?['Approver']?['Email'])` |
| Safe numeric default | `coalesce(triggerBody()?['Amount'], 0)` |

### Email &amp; Notification Recipes

| Use Case | Expression |
|----------|-----------|
| Deep link to Power Apps form | `concat('https://apps.powerapps.com/play/e/', '&lt;app-id&gt;', '?formId=', triggerBody()?['ID'])` |
| Email body with line breaks | `replace(concat('Request ID: ', triggerBody()?['ID'], '\nStatus: ', triggerBody()?['Status']?['Value']), '\n', decodeUriComponent('%0D%0A'))` |
| Formatted email subject | `concat('[IOI] ', triggerBody()?['FormType']?['Value'], ' #', triggerBody()?['ID'], ' — ', triggerBody()?['Status']?['Value'])` |
| Comma-separated CC list | `join(createArray('user1@ioi.com', 'user2@ioi.com'), ';')` |
| Dynamic approver email | `concat(triggerBody()?['Approver']?['Email'])` |

### SharePoint Filter Query Builders

| Use Case | Expression |
|----------|-----------|
| Filter by FormCode | `concat('FormCode eq ''', triggerBody()?['FormCode']?['Value'], '''')` |
| Filter by status + form | `concat('(Status/Value eq ''Active'') and (FormCode eq ''', triggerBody()?['FormCode']?['Value'], ''')')` |
| Filter by person (email) | `concat("AssignedTo/Email eq '", triggerBody()?['AssignedTo']?['Email'], "'")` |
| Filter by ID | `concat('ID eq ', triggerBody()?['ID'])` |
| Filter by date range (ISO) | `concat("(Created ge '", formatDateTime(startOfDay(utcNow()), 'yyyy-MM-ddTHH:mm:ssZ'), "')")` |

### String Manipulation Recipes

| Use Case | Expression |
|----------|-----------|
| Extract GUID from URL | `first(skip(split('&lt;url&gt;', '/'), sub(length(split('&lt;url&gt;', '/')), 1)))` |
| Remove spaces | `replace('&lt;text&gt;', ' ', '')` |
| First 50 chars + ellipsis | `concat(substring('&lt;text&gt;', 0, 50), if(greater(length('&lt;text&gt;'), 50), '...', ''))` |
| Extract domain from email | `substring('&lt;email&gt;', add(indexOf('&lt;email&gt;', '@'), 1))` |
| Combine first + last name | `trim(concat(triggerBody()?['FirstName'], ' ', triggerBody()?['LastName']))` |
| Title case (first letter) | `concat(toUpper(substring('&lt;text&gt;', 0, 1)), toLower(substring('&lt;text&gt;', 1, sub(length('&lt;text&gt;'), 1))))` |

### Condition &amp; Branching Patterns

| Use Case | Expression |
|----------|-----------|
| Multi-condition status check | `or(equals(status, 'Approved'), equals(status, 'Auto-Approved'))` |
| Field changed guard | `if(equals(triggerBody()?['Status'], triggerOutputs()?['body/Status']), false, true)` |
| Required field validation | `if(equals(empty(triggerBody()?['Title']), true), 'Title is required', 'OK')` |
| Role-based routing | `if(equals(triggerBody()?['Department']?['Value'], 'IT'), 'send-to-it@ioi.com', 'send-to-hr@ioi.com')` |
| Business hours check | `if(and(greater(int(formatDateTime(utcNow(), 'HH')), 8), less(int(formatDateTime(utcNow(), 'HH')), 17)), 'During', 'After')` |

### Counter &amp; Auto-Numbering

| Use Case | Expression |
|----------|-----------|
| Year-serial number | `concat(formatDateTime(utcNow(), 'yyyy'), '/', string(add(int(coalesce(variables('LastSerial'), 0)), 1)))` |
| Formatted ticket number | `concat('IT-', formatDateTime(utcNow(), 'yy'), '-', substring(concat('0000', triggerBody()?['ID']), sub(length(concat('0000', triggerBody()?['ID'])), 4)))` |
| Increment variable | `add(variables('Counter'), 1)` |
| Leading zeros (pad to 4) | `concat(substring('0000', 0, sub(4, length(string(&lt;num&gt;)))), string(&lt;num&gt;))` |

### JSON &amp; Array Manipulation

| Use Case | Expression |
|----------|-----------|
| Parse SharePoint response | `json(string(body('Get_items')))?['d']?['results']` |
| Get first matching item | `first(where(body('Get_items')?['d']?['results'], item()?['Title']?['Value'], 'Target'))` |
| Map array to single property | `select(body('Get_items')?['value'], 'Title')` |
| Filter non-empty items | `where(body('Get_items')?['value'], not(empty(item()?['Email'])))` |
| Count matching items | `length(where(body('Get_items')?['value'], equals(item()?['Status']?['Value'], 'Active')))` |

---

## IOI Domino → M365 Migration Patterns

Common patterns used in IOI form approval flows.

### Status Transition Expressions

| Pattern | Expression |
|---------|-----------|
| Status → on approve | `'Approved'` |
| Status → on reject | `'Rejected'` |
| Status → on withdraw | `'Withdrawn'` |
| Status with remarks | `json(concat('{"Status":"', triggerBody()?['NewStatus']?['Value'], '","Remarks":"', coalesce(triggerBody()?['Remarks'], ''), '"}'))` |
| Multi-field approval update | `json(concat('{"Status":"Approved","ApprovedDate":"', formatDateTime(utcNow(), 'yyyy-MM-ddTHH:mm:ssZ'), '","ApprovedBy":"', triggerBody()?['Approver']?['Email'], '"}'))` |

### Flow Error Handling

| Use Case | Expression |
|----------|-----------|
| Terminate on missing data | `if(equals(triggerBody()?['ID'], null), 'Missing ID', 'OK')` |
| Log error + terminate | `json(concat('{"status": "failed", "error": "', actions('Get_item')?['statusCode'], '", "item": "', triggerBody()?['ID'], '", "time": "', utcNow(), '"}'))` |
| Scoped error catch | `result('Try_block')?['error']` |

---

## Advanced Recipe Patterns

Complex multi-function expressions for real-world automation scenarios.

### Approval Workflow Patterns

| Use Case | Expression |
|----------|-----------|
| Multi-level approval status | `if(equals(triggerBody()?['ApprovalStage']?['Value'], 'Stage1'), 'Pending HOD', if(equals(triggerBody()?['ApprovalStage']?['Value'], 'Stage2'), 'Pending Director', 'Approved'))` |
| SLA breach check (48 hours) | `if(greater(div(sub(ticks(utcNow()), ticks(triggerBody()?['Created'])), 864000000000), 2), 'SLA Breached', 'Within SLA')` |
| Approval deadline = 3 business days | `addDays(utcNow(), if(equals(dayOfWeek(utcNow()), 5), 5, if(equals(dayOfWeek(utcNow()), 6), 4, 3)))` |
| Auto-escalate after 7 days | `if(greater(div(sub(ticks(utcNow()), ticks(body('Get_item')?['Created'])), 864000000000), 7), variables('EscalationManager'), body('Get_item')?['Approver']?['Email'])` |
| Conditional approver by amount | `if(greater(int(triggerBody()?['Amount']), 10000), 'director@ioi.com', if(greater(int(triggerBody()?['Amount']), 5000), 'hod@ioi.com', 'supervisor@ioi.com'))` |

### Data Validation &amp; Cleanup

| Use Case | Expression |
|----------|-----------|
| Validate email format | `if(and(not(equals(indexOf(triggerBody()?['Email'], '@'), -1)), not(equals(indexOf(triggerBody()?['Email'], '.'), -1))), 'Valid', 'Invalid email')` |
| Normalize phone number | `replace(replace(replace(trim(triggerBody()?['Phone']), ' ', ''), '-', ''), '(', '')` |
| Extract numeric value from string | `int(replace(replace(triggerBody()?['Amount'], ',', ''), 'RM', ''))` |
| Check if date is future | `if(greater(ticks(triggerBody()?['TargetDate']), ticks(utcNow())), 'Future', 'Past')` |
| Ensure minimum length | `if(greater(length(coalesce(triggerBody()?['Title'], '')), 0), coalesce(triggerBody()?['Title'], ''), 'Title required')` |

### PDF &amp; File Attachment Handling

| Use Case | Expression |
|----------|-----------|
| Build attachment file name | `concat(triggerBody()?['FormCode']?['Value'], '_', triggerBody()?['ID'], '_', formatDateTime(utcNow(), 'yyyyMMdd_HHmmss'), '.pdf')` |
| Get file name from attachment | `triggerBody()?['Attachment']?['Name']` |
| Get file content as base64 | `triggerBody()?['Attachment']?['ContentBytes']` |
| Check attachment size < 10MB | `if(less(int(div(length(triggerBody()?['Attachment']?['ContentBytes']), 1048576)), 10), 'OK', 'File too large')` |
| Count attachments | `length(body('Get_attachments')?['value'])` |

### Power Apps Deep Link Patterns

| Use Case | Expression |
|----------|-----------|
| Canvas app deep link (edit) | `concat('https://apps.powerapps.com/play/e/', variables('AppId'), '?formId=', triggerBody()?['ID'], '&mode=edit')` |
| Canvas app deep link (view) | `concat('https://apps.powerapps.com/play/e/', variables('AppId'), '?formId=', triggerBody()?['ID'])` |
| Deep link with department param | `concat('https://apps.powerapps.com/play/e/', variables('AppId'), '?department=', triggerBody()?['Department']?['Value'], '&formId=', triggerBody()?['ID'])` |
| Link with tenant fallback | `concat('https://apps.powerapps.com/play/e/', coalesce(variables('AppId'), 'default-app-id'), '?formId=', triggerBody()?['ID'])` |

### HTTP &amp; REST API Patterns

| Use Case | Expression |
|----------|-----------|
| Build JSON body for HTTP | `concat('{"recordId": "', triggerBody()?['ID'], '", "status": "Approved", "timestamp": "', utcNow(), '"}')` |
| Parse HTTP response | `json(body('HTTP_action'))?['result']` |
| Build OData query URL | `concat('https://graph.microsoft.com/v1.0/users/', triggerBody()?['Requester']?['Email'], '?$select=displayName,jobTitle,department')` |
| HTTP status check | `if(equals(body('HTTP_action')?['statusCode'], 200), 'OK', concat('Error: ', body('HTTP_action')?['statusCode']))` |
| Build multi-filter OData | `concat("$filter=FormCode eq '", triggerBody()?['FormCode']?['Value'], "' and Status eq 'Active'&$top=50&$orderby=Created desc")` |

### Debugging &amp; Troubleshooting Expressions

| Use Case | Expression |
|----------|-----------|
| Dump all trigger properties | `json(xml(triggerBody()))` |
| Check action output shape | `string(outputs('ActionName'))` |
| Count output items | `length(body('Get_items')?['value'])` |
| Test path exists | `if(equals(body('Get_item')?['Title'], null), 'Path missing', 'Path exists')` |
| Debug conditional logic | `if(equals(triggerBody()?['Status']?['Value'], 'Approved'), concat('DEBUG: Approved at ', utcNow()), concat('DEBUG: Status is ', coalesce(triggerBody()?['Status']?['Value'], 'NULL')))` |

---

## .NET Format Specifiers Quick Reference

Common format strings for `formatDateTime()` and `formatNumber()`.

### Date Format Specifiers

| Specifier | Output Example | Description |
|-----------|---------------|-------------|
| `yyyy-MM-dd` | 2026-07-04 | ISO date |
| `dd MMM yyyy` | 04 Jul 2026 | Friendly date |
| `dd/MM/yyyy` | 04/07/2026 | UK/Malaysia date |
| `MM/dd/yyyy` | 07/04/2026 | US date |
| `yyyy-MM-ddTHH:mm:ssZ` | 2026-07-04T08:30:00Z | ISO 8601 |
| `HH:mm` | 08:30 | 24-hour time |
| `hh:mm tt` | 08:30 AM | 12-hour time |
| `dddd, dd MMM yyyy` | Saturday, 04 Jul 2026 | Full date |
| `MMM yyyy` | Jul 2026 | Month year |
| `yyyyMMdd` | 20260704 | Compact date |
| `yyyy-MM` | 2026-07 | Year-Month |

### Number Format Specifiers

| Specifier | Input | Output | Description |
|-----------|-------|--------|-------------|
| `N2` | 1234.5678 | 1,234.57 | Number with 2 decimals |
| `C` | 1234.56 | $1,234.56 | Currency (locale-aware) |
| `C2` | 1234.56 | $1,234.56 | Currency with 2 decimals |
| `P` | 0.1234 | 12.34% | Percentage |
| `00000` | 42 | 00042 | Zero-padded integer |
| `0.00` | 5.1 | 5.10 | Two decimal places |
| `#,###` | 1234567 | 1,234,567 | Thousands separator |

### Windows Time Zone IDs (Common)

| Zone ID | Region |
|---------|--------|
| `Singapore Standard Time` | Singapore/Malaysia (UTC+8) |
| `Tokyo Standard Time` | Japan (UTC+9) |
| `India Standard Time` | India (UTC+5:30) |
| `GMT Standard Time` | UK/Ireland (UTC+0) |
| `Pacific Standard Time` | US West Coast (UTC-8) |
| `Eastern Standard Time` | US East Coast (UTC-5) |
| `New Zealand Standard Time` | NZ (UTC+12) |
