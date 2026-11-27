// News-image entry for 27 November 2026.
//
// The image itself is drawn by draw.py (Python + Pillow) and lives next to
// this file as entry.png. This program's only job is to hand an exact copy
// of that file to the grader, at $MAKEFUN_OUTPUT_DIR/entry.png (or
// /output/entry.png when the variable is unset).
//
// Run it outside the grader like this:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

const here = new URL('.', import.meta.url).pathname;
const imageFile = join(here, 'entry.png');

let image: Buffer;
try {
  image = readFileSync(imageFile);
} catch {
  throw new Error(`entry.png is missing next to main.ts (looked at ${imageFile})`);
}

const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? '/output');
mkdirSync(outDir, { recursive: true });

const target = join(outDir, 'entry.png');
writeFileSync(target, image);

const bytes = statSync(target).size;
console.log(`entry.png (${bytes} bytes) -> ${target}`);
