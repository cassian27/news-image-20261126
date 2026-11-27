// make.fun news-image-20261126 entry (Node 22, standard library only).
//
// The entry is a single finished image. entry.png is the 1024x1024
// newspaper front page for Thursday 26 November 2026, drawn at build time
// by render_poster.py from the verified stories in stories.json. This
// program does nothing but copy that image to the output directory, so a
// graded run is deterministic by construction: the same input bytes always
// produce the same output bytes. There is no network access at runtime.
//
// To run it by hand:
//   MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

// The gate takes at most 1 MiB. Fail loudly here instead of shipping an
// oversized image and failing the run silently.
const MAX_BYTES = 1048576;

// The first eight bytes of every PNG. Check them so a corrupt or
// misnamed source file fails here with a clear message instead of
// shipping bad bytes that the grader would reject.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

// The grader sets /output; outside the grader, MAKEFUN_OUTPUT_DIR stands
// in for it. Default to /output so a bare `node main.ts` behaves the same.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');

// Make sure the destination exists: the grader's /output is pre-made,
// but a local run with MAKEFUN_OUTPUT_DIR=out should just work.
if (!existsSync(outDir)) {
  mkdirSync(outDir, { recursive: true });
}

const source = readFileSync(src);
if (!source.subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error('entry.png is not a PNG file (bad signature)');
}

copyFileSync(src, dest);

// The run must be deterministic: the bytes written have to be exactly
// the bytes the repo holds, so compare them against the source bytes
// already read above instead of trusting the copy.
const written = readFileSync(dest);
if (!written.equals(source)) {
  throw new Error('entry.png copy differs from the repo image');
}

const bytes = statSync(dest).size;
if (bytes > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB limit`);
}

// Log the digest of what was written: two runs that print the same
// digest wrote the same image, which is the determinism the gate wants.
const digest = createHash('sha256').update(written).digest('hex');
console.log(`wrote ${dest} (${bytes} bytes, sha256 ${digest})`);
