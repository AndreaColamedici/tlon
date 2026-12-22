#!/bin/bash
# Rigenera press.html e press-en.html dal dossier mappatura-citazioni del Castello
# e pubblica su tlon.it se qualcosa e' cambiato. Gira da launchd (it.tlon.press), ogni lunedi alle 7:30.
# Legge il dossier da origin/main del Castello (non dal clone locale, che puo'
# essere disallineato) e lavora in un worktree temporaneo, senza toccare il clone
# di lavoro di tlon-site.
set -euo pipefail
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
CASTELLO=$HOME/castello
SITO=$HOME/Claude/tlon-site
TMP=$(mktemp -d)
pulisci() { git -C "$SITO" worktree remove --force "$TMP/wt" 2>/dev/null || true; git -C "$SITO" worktree prune; rm -r "$TMP"; }
trap pulisci EXIT
echo "== $(date '+%F %T')"
git -C "$CASTELLO" fetch -q origin
mkdir "$TMP/dossier"
git -C "$CASTELLO" archive origin/main lavori/mappatura-citazioni/citazioni | tar -x -C "$TMP/dossier"
git -C "$SITO" fetch -q origin
git -C "$SITO" worktree add -q --detach "$TMP/wt" origin/main
cd "$TMP/wt"
PRESS_DOSSIER="$TMP/dossier/lavori/mappatura-citazioni/citazioni" python3 tools/genera-press.py
# la pagina porta la data di generazione: se cambia solo quella, non si pubblica nulla
if python3 - <<'PY'
import re,subprocess,sys
pat=re.compile(r'\b\d{1,2} (gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre) \d{4}\b|\b(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}\b')
for f in ('press.html','press-en.html'):
    vecchio=subprocess.run(['git','show','HEAD:'+f],capture_output=True,text=True).stdout
    if pat.sub('D',vecchio)!=pat.sub('D',open(f).read()): sys.exit(1)
sys.exit(0)
PY
then echo "nessuna voce nuova"; exit 0; fi
n=$(grep -o 'class="voce"' press.html | wc -l | tr -d ' ')
git add press.html press-en.html
git commit -q -m "Press: rigenerata in automatico dal dossier del Castello ($n voci)"
git push -q origin HEAD:main
echo "pubblicata ($n voci)"
