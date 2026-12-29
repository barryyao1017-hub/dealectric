#!/bin/bash
# Page flow (DLC-369): publish what this checkout has committed. Merge origin/main (the sweep and other sessions push
# there all day), rebuild docs/ from the merged src/, push to main; retried when main moves during the build.
# Usage: bash tools/pageflow/publish.sh     (run.py deploys the Worker afterwards when worker/src/links-map.json changed)
set -u
cd "$(dirname "$0")/../.."
log(){ echo "[publish $(date +%H:%M:%S)] $*"; }
if [ -n "$(git status --porcelain src docs worker/src | grep -v -e 'docs/offers.json$' -e 'docs/price-history.json$' -e 'docs/app-data.json$')" ]; then log "src/ or docs/ dirty: commit or finish the apply first"; exit 2; fi
git checkout -q -- docs/offers.json docs/price-history.json docs/app-data.json 2>/dev/null
# The apply step's builds rewrite growth/stock/ (facts snapshot, page queue: src/facts.py) without committing it; a dirty
# file there made the merge below refuse silently, so every push was non-fast-forward (2026-12-06-pf-02). Commit it first.
if [ -n "$(git status --porcelain growth/stock)" ]; then git add -A growth/stock && git commit -q -m "pageflow: facts snapshot from the apply build"; fi
for try in 1 2 3 4; do
  git fetch -q origin || { log "fetch failed"; exit 3; }
  if ! git merge-base --is-ancestor origin/main HEAD; then
    python3.12 tools/repolock.py run pageflow-publish -- bash -c '
      set -u
      git merge -q --no-commit origin/main >/dev/null 2>&1
      git rev-parse -q --verify MERGE_HEAD >/dev/null || { echo "merge did not start (dirty tree?)"; git status --short | head -5; exit 8; }
      for f in $(git diff --name-only --diff-filter=U); do
        case "$f" in
          docs/*|worker/src/links-map.json|worker/src/dash-meta.json|growth/stock/*) git checkout --theirs -- "$f" 2>/dev/null || git rm -q --cached "$f"; git add -A -- "$f" ;;   # rebuilt below
          growth/focus/ab/LIBRARY.md|growth/focus/ab/library.json) git checkout --theirs -- "$f"; git add -- "$f"; REINDEX=1 ;;   # generated index: rebuilt below
          growth/pageflow/ledger.json) git checkout --ours -- "$f"; git add -- "$f" ;;   # regenerated on every run
          *) echo "UNRESOLVED $f"; git merge --abort; exit 4 ;;
        esac
      done
      python3.12 -c "import ast; [ast.parse(open(f).read()) for f in (\"src/gaps.py\",\"src/products.py\")]" || { echo "merged src does not parse"; git merge --abort; exit 5; }
      REPOLOCK_HELD=1 python3.12 src/build.py > "${TMPDIR:-/tmp}/pageflow-publish-build.log" 2>&1 || { echo "build failed after merge"; tail -5 "${TMPDIR:-/tmp}/pageflow-publish-build.log"; git merge --abort; exit 6; }
      # DLC-515: the guard was piped through tail, which dropped its exit code, so a refusal was printed and the merge went on
      g=$(python3.12 tools/docsguard.py 2>&1) || { echo "docs guard refused after the merge build: $(echo "$g" | tail -2)"; git merge --abort; exit 9; }
      echo "$g" | tail -1
      if [ "${REINDEX:-}" = 1 ]; then python3.12 tools/research_library.py build >/dev/null 2>&1; git add growth/focus/ab/LIBRARY.md growth/focus/ab/library.json; fi
      git add -A src docs worker/src growth/stock
      git commit -q --no-edit -m "Merge main into the page flow run; docs rebuilt from the merged src" || echo "merge commit did not land; the push below will be refused and the loop tries again"
    ' || { log "merge failed ($?)"; exit 1; }
  fi
  if git push -q origin HEAD:main; then log "pushed $(git rev-parse --short HEAD)"; exit 0; fi
  log "push rejected (main moved), try $try"
done
exit 7
