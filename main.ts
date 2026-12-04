// Entry program for make.fun news-image-20261204.
//
// The picture is drawn by draw.py (Pillow) and shipped in this repository
// as entry.png. This program just validates that file - a real PNG, at
// most 1 MiB and at most 1024 by 1024 pixels - and copies it byte for
// byte to the output directory. It uses only the Node standard library,
// touches no network, reads no clock and rolls no dice, so two runs
// always write the same bytes.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(fileURLToPath(import.meta.url));
const INPUT = join(ROOT, "entry.png");
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const OUTPUT = join(OUTPUT_DIR, "entry.png");

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

function abort(message: string): never {
  console.error(`entry: ${message}`);
  process.exit(1);
}

let data: Buffer;
try {
  data = readFileSync(INPUT);
} catch {
  abort(`cannot read ${INPUT}`);
}
if (data.length > MAX_BYTES) {
  abort(`entry.png is ${data.length} bytes, above the 1 MiB limit`);
}
if (!data.subarray(0, 8).equals(PNG_MAGIC)) {
  abort("entry.png does not start with the PNG signature");
}

// Pixel dimensions live in the IHDR chunk at fixed offsets.
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > MAX_SIDE || height > MAX_SIDE) {
  abort(`entry.png is ${width}x${height}, above the 1024x1024 limit`);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
copyFileSync(INPUT, OUTPUT);
if (statSync(OUTPUT).size !== data.length) {
  abort("output size does not match entry.png");
}
console.log(`entry: wrote ${OUTPUT} (${width}x${height}, ${data.length} bytes)`);
