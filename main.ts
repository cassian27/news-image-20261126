// Copy the pre-rendered poster into the grader's output directory.
// Standard library only: no subprocess, no renderer, no network.
// Paths are resolved from this file's own location, never the cwd.
import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const source = join(dirname(fileURLToPath(import.meta.url)), "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

function sha256(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

if (!existsSync(source)) {
  console.error(`missing poster: ${source}`);
  process.exit(1);
}

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const head = readFileSync(source).subarray(0, 8);
if (!head.equals(PNG_SIGNATURE)) {
  console.error(`not a PNG: ${source}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const size = statSync(target).size;
if (size === 0) {
  console.error(`empty output: ${target}`);
  process.exit(1);
}

const sourceHash = sha256(source);
const targetHash = sha256(target);
if (sourceHash !== targetHash) {
  console.error(`hash mismatch: ${sourceHash} != ${targetHash}`);
  process.exit(1);
}

if (!readFileSync(source).equals(readFileSync(target))) {
  console.error(`bytes differ: ${source} != ${target}`);
  process.exit(1);
}

console.log(`wrote ${target} (${size} bytes, sha256 ${targetHash})`);
