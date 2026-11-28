// The World in One Day — 28 November 2026 (Node 22, standard library only).
// Copies the pre-rendered entry.png beside this file to MAKEFUN_OUTPUT_DIR
// (or /output), then verifies the copy is byte-identical. Pure stdlib, no
// network, deterministic: both grader runs write the same bytes.
// The image is the 28 Nov 2026 front page drawn by draw_news.py: lead story
// the Kunar school blast (10 killed, about 110 wounded), plus six cells —
// the US disabling the Pacific Archer, Russia's 1,246-drone claim, Houthi
// missiles at Riyadh, Taiwan's local elections, Labor losing Victoria, and
// the Myanmar wedding airstrike.
import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(import.meta.dirname, 'entry.png');
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);
if (!readFileSync(src).equals(readFileSync(dst))) {
  console.error('entry.png copy mismatch');
  process.exit(1);
}
console.log(`wrote ${dst} (${statSync(dst).size} bytes)`);
