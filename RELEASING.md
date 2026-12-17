# Releasing help pages with ts-app

How help pages follow the ts-app release that ships their feature, so that the chatbot and the help of an environment never describe a feature the customers of that environment do not have.

**Status.** What exists today: the rules below, the branch `release/3.3.x`, the tag `3.3.105`, the GitHub rulesets (see *Protections*) and the DEV knowledge base following `main` (`kb-sync`). What does not exist yet: the PRD knowledge base and the workflow `kb-sync-prd` that lifts it. Until then, tagging is already worth doing: the tags are the start point of the PRD help.

## The model in one paragraph

`main` holds the help of the **next ts-app release**. DEV (and the DEV chatbot knowledge base) follow `main`. PRD follows a **tag**: the tag named like the ts-app version that is deployed in PRD (`3.4.20`). When a new ts-app version goes to PRD, `kb-sync-prd` rebuilds the PRD knowledge base from that version's tag; the difference to the previous tag arrives all at once, nothing is calculated per page.

## For authors: a help PR

1. Branch from `main` (`docs/<topic>`), open a PR to `main`. Name the ts-app version that ships the feature in the PR title (`... (ts-app 3.4.20)`).
2. **Is that version the next release?**
   - Yes: merge when the ts-app change is merged (or released together with it).
   - No (a later release): keep the PR open (draft) until that release is the next one. **Merge order is release order**, otherwise `main` contains pages of a release that has not been shipped and the tag of the earlier release cannot be put on `main` (see the maintenance branch below).
3. No AI attribution in commit messages, tags or PR descriptions (same rule as ts-app).

## For the release owner: tagging

Do this when the ts-app version is live in PRD (or, for the lift workflow, when it is about to be deployed):

```bash
git fetch origin --tags
# 1. what is new since the previous tag? Every PR must name a ts-app version <= the one you tag.
git log --first-parent --format='%h %s' <previous-tag>..origin/main
# 2. tag main (lightweight, name = ts-app version, no "v") and push the tag
git tag 3.4.20 origin/main
git push origin 3.4.20
```

- A tag is **lightweight** and named exactly like the ts-app version (`X.Y.Z`).
- **Never move or delete a tag that PRD has used** (the ruleset blocks it for everyone but organisation admins).
- A ts-app version without help changes needs no tag of its own: the lift uses the highest tag at or below the deployed version.

## When a later-release page was merged early: maintenance branch

If `main` already contains a page of a later release, the state of the earlier release is not a commit of `main`. Build it on a branch `release/X.Y.x` from the last good merge and tag that. The first case, as a template:

```bash
# PRD runs ts-app 3.3.105; main also holds PR #12 (ts-app 3.4.13)
git switch -c release/3.3.x 422f098                      # last main state before PR #12
git merge --no-ff <branch of PR #10> <branch of PR #11>  # pages for <= 3.3.105 that were merged after PR #12
git diff --stat release/3.3.x origin/main                # must be exactly the pages of PR #12
git tag 3.3.105 && git push origin release/3.3.x 3.3.105
```

Later fixes to the help of that release go by PR into `release/3.3.x` (and forward to `main`).

## Protections (GitHub rulesets, `TrustSource/ts-docs`)

| Ruleset | Applies to | Rules |
|---|---|---|
| Default branch | `main` | no delete, no force-push, PR required |
| Release branches | `release/*` | no delete, no force-push, PR required |
| Release tags | all tags | no delete, no move |

Only organisation admins can bypass. Use the bypass only to correct a mistake (for example a tag that PRD has not used yet) and note it in the PR or the rollout log.

## Open points

- Urgent correction of a page that PRD already shows, without a new ts-app version: proposed is a PR into `release/X.Y.x` and a manual run of `kb-sync-prd` on that branch (tag stays untouched). To be decided when `kb-sync-prd` exists.
- The public site is still published from `main`, so it runs ahead of PRD. Publishing it from the tag too would make site and chat identical.
- ts-app has `develop`, an automatic version tag (`version-tag.yml`) and a CHANGELOG; ts-docs has none of these (decision pending).
