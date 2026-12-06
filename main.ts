// World news poster: Sunday, 6 December 2026.
//
// The image is entry.png beside this file (drawn by render.py with PIL:
// a date header and one panel per story). This program copies it to
// /output/entry.png. Node 22, standard library only.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });
const dest = join(out, 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), dest);

// The gate takes a PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels.
// entry.png is checked here so a local run shows a problem before submit;
// the gate itself re-checks the whole file.
import { readFileSync } from 'node:fs';
const bytes = readFileSync(dest);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => bytes[i] === v);
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;
if (!isPng || bytes.length > 1048576 || width > 1024 || height > 1024) {
  console.error(`main.ts: entry.png is ${bytes.length} bytes, ${width}x${height} (limits: PNG, 1 MiB, 1024x1024)`);
}
