# API keys

> [!NOTE]
> **Required role:** `account_admin` for company API keys. Every user can create personal access keys in the [profile](../08-personal/03-profile.md).

API keys let scanners, CI/CD pipelines and integrations call the [REST API](../09-rest-api/index.md) without a login. Each key carries a name and a scope that limits what it may do.

Open **Administration → API keys**. The page **Scanners & API keys** opens with a card for each key type:

| Card | What it manages |
|---|---|
| **API keys** | Standard keys for the REST API (this page). |
| **Release keys** | Keys that publish the documents of one approved release. See [Release keys](04b-release-keys.md). |
| **CSAF feed keys** | TLP-scoped keys for the CSAF document feed. Shown only if your account has the CSAF feature. See [CSAF](../04-outbound/04-csaf.md). |

Select **API keys** to see the key list. To check how often keys are used, see [API usage](04a-api-usage.md).

Besides the columns shown below, the list has a **Projects** column: **All projects** for a key that covers the whole company, otherwise the names of the projects the key is restricted to (with "+N more" when the list is long). See [Restrict a key to projects](#restrict-a-key-to-projects).

![The API keys list with the columns Created, Number, Key (partial view), Name, Scopes and Last used, and the actions Copy, Usage, Unpublish and Delete in each row.](../../assets/images/v3/06-administration/04-api-keys-list.png)

## Create a key

1. Select **Create key**.
2. Enter a **Name**. Pick a name that tells you who or what uses the key, for example the pipeline or the cost centre. The name appears in the key list and in the [usage statistics](04a-api-usage.md).
3. Select one or more **Scopes**.
4. Optional: under **Restrict to projects**, select the projects the key may access. Leave the field empty for a key that covers all projects. See [Restrict a key to projects](#restrict-a-key-to-projects).
5. Select **Create**.

The new key starts unpublished. Select **Publish** in its row to activate it. The full key is never displayed: the list shows only a partial view, and the clipboard button copies the complete key once the key is published.

> [!NOTE]
> The create dialog always requires at least one scope.

## Scopes

A scope is a role name, for example `developer`, `manager` or `compliance_manager`. A key may call an operation only if at least one of its scopes is allowed to. A call outside the scope fails with `403`.

Pick the smallest scope that does the job. A scanner that only submits scans needs `developer`, not `account_admin`. [API scopes](../10-roles-permissions/09-api-scopes.md) lists which scope may call which operation.

### Change a scope

A scope cannot be changed after the key is created. To give a pipeline a different scope:

1. Create a new key with the same name and the new scope.
2. Replace the old key in the pipeline or integration.
3. Unpublish and delete the old key.

The new key is a different key, so the secret changes and every place that uses it must be updated. Because the name is the same, the logs and the [usage statistics](04a-api-usage.md) still show the activity under that name.

> [!TIP]
> If you widen a scope, make that visible in the name of the successor, for example `ci-scanner` → `ci-scanner-manager`. A reader of the logs then sees at a glance that the permissions changed.

## Restrict a key to projects

A company key covers the whole company by default. To limit a pipeline or integration to the projects it works on, select those projects under **Restrict to projects** when you create the key. The restriction comes on top of the scope: the key may still call only what its scopes allow, and only for its projects.

The projects are fixed once the key is created. To change them, create a new key with the right projects, replace the old key in the pipeline, then unpublish and delete the old key, as for [a scope change](#change-a-scope).

A restricted key:

- Reads and changes the modules, scans, approvals, risks and reports of its own projects.
- Sees only its own projects in lists, for example the project, module and scan lists.
- Gets `403` with `"API key is restricted to other projects"` for any other project.
- Gets the same `403` for company-wide calls: creating or deleting projects, the dashboard, the component check, products, users and CSAF.
- Needs a `projectId` or `moduleId` for project reports. Without one the call fails with `400`.
- May leave out the project name when it uploads a scan, if it is restricted to exactly one project. The scan goes into that project.

Personal access keys cannot be restricted. They always cover the whole company.

> [!TIP]
> Give each pipeline its own restricted key. If a key leaks, it exposes only the projects of that pipeline, and you can replace it without touching the others.

## Publish and unpublish

An unpublished key is switched off: requests that use it are rejected with `403`. You can publish it again at any time.

| Action | Effect |
|---|---|
| **Publish** | Activates the key. Needs a scope. |
| **Unpublish** | Pauses the key. The copy button is disabled while the key is unpublished. |

## Delete a key

Only an unpublished key can be deleted. Select **Delete** in its row and type the key name to confirm. Deleting cannot be undone. Requests made earlier stay in the logs under the key name, and you can create a new key with the same name (see [Change a scope](#change-a-scope)).

## Personal access keys

Every user can create a key for themselves under **Profile → Personal access keys**.

- The key takes over your roles in the current company as its scope. You cannot choose a scope.
- The key always covers all projects of the company. It cannot be [restricted to projects](#restrict-a-key-to-projects).
- Only you can publish, unpublish or copy it. It also appears in the company key list, marked in the **PAK** column.
- The profile offers publish, unpublish and copy, but no delete.

> [!TIP]
> Use a company API key, not a personal one, for pipelines that run for a long time. A personal key follows your own roles and account.

## Related

- [API usage](04a-api-usage.md)
- [Release keys](04b-release-keys.md)
- [REST API authentication](../09-rest-api/01-authentication.md)
- [API scopes](../10-roles-permissions/09-api-scopes.md)
