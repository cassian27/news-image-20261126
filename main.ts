// Entry point: render the poster with the Python renderer beside this
// file and write it to the output directory (MAKEFUN_OUTPUT_DIR, else
// /output). Deterministic: the renderer takes no input but stories.json
// and writes identical bytes on every run.
import { execFileSync } from 'node:child_process';
import { mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

const here = dirname(fileURLToPath(import.meta.url));
const target = join(outDir, 'entry.png');
execFileSync('python3', [join(here, 'render_poster.py'), target], {
  stdio: 'inherit',
  // Pin the hash seed so the renderer cannot vary between runs.
  env: { ...process.env, PYTHONHASHSEED: '0' },
});

// Fail loudly instead of silently leaving a stale or empty image behind.
const written = statSync(target);
if (written.size === 0) throw new Error('rendered entry.png is empty');
console.log(`wrote ${target} (${written.size} bytes)`);
