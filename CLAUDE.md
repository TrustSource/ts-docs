# ts-docs — working rules

ts-docs follows the same principles as `eacg-gmbh/ts-app` (see its `CLAUDE.md`). The help pages are tied to the ts-app release that ships the feature.

## Commits and pull requests

- Do NOT add `Co-Authored-By: Claude` or any AI attribution to git commit messages, tags or PR descriptions.
- Changes reach `main` through a pull request (ruleset on the default branch: no delete, no force-push, PR required).
- Commit subjects follow the existing style (`docs(v3): ...`, `docs(ce): ...`, `tools(...)`, `ci: ...`). A page that describes a feature names the ts-app version that ships it, in the PR title or description (for example `(ts-app 3.3.87)`).

## Branches and tags

- `main` is the docs state of the **next ts-app release**. The DEV knowledge base follows `main` (`kb-sync`), so authors can see how the chatbot answers a new page before it is released. The public site is published from `main` as well.
- **Merge order is release order.** A page for a feature that is further out than the next release stays on its branch until its release is the next one. If a later-release page was merged early, the docs state of the older release lives on a maintenance branch `release/X.Y.x` (first case: `release/3.3.x`, because PR #12 for 3.4.13 was merged before the pages for 3.3.81 and 3.3.87).
- **Tags** are lightweight (like ts-app), named exactly like the ts-app version (`X.Y.Z`, no `v`), and mark the docs state that belongs to that ts-app release. The PRD knowledge base is built from the tag of the ts-app version that is deployed in PRD (second workflow `kb-sync-prd`, GitHub environment `prd`). A tag that PRD has used is never moved.
- GitHub rulesets protect `main`, `release/*` (no delete, no force-push, PR required) and all tags (no delete, no move); only organisation admins can bypass. Step-by-step instructions for authors and the release owner: [RELEASING.md](RELEASING.md).
- Tag `3.3.105` (branch `release/3.3.x`) is the start point of the PRD help: the docs state of ts-app 3.3.105, which PRD runs.
