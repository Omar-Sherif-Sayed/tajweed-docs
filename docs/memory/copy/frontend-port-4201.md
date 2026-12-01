---
name: frontend-port-4201
description: "tajweed-frontend package.json keeps the author's local `--port 4201` — never commit it; strip it before a commit that touches package.json, put it back after"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 36ce3ae9-66d4-4e24-a85b-53b772cc5e5e
  modified: 2026-12-01T16:39:42.701Z
---

The author's `tajweed-frontend/package.json` has `"start": "ng serve --port 4201"` — a local change only, because his
other projects use port 4200. Leave it uncommitted. When a task changes `package.json` for real (a dependency, a
script), commit those changes as usual but first set `start` back to `ng serve`, commit and push, then restore
`--port 4201` in the working copy.

**Why:** the author, 2026-12-01: «ماترفعهوش… لو اي تغيير حصل في الملف ممكن ترفع التغييرات كلها… ولكن تبقي تشيل ال port
قبل الرفع وترجعه تاني بعدها».

**How to apply:** every frontend commit — `git add -A -- . ':!package.json'` unless package.json has other changes;
then strip, stage, commit, restore. Related: [[tajweed-working-agreement]]. Also: the Angular CLI analytics id (a
UUID) in `angular.json` is never committed; `"cli": { "analytics": false }` IS committed (the author, 2026-12-01: «عادي
نقدر نرفعها علشان ماييجيش id جديد») — it stops the CLI from writing a new id.
