// news-image-20261129 entrypoint.
//
// The poster is drawn ahead of time by compose_poster.py and shipped as
// entry.png at this repository's root. This program's only job is to put
// that shipped image where the grader looks for it.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// In the grading container MAKEFUN_OUTPUT_DIR is /output.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const root = new URL(".", import.meta.url).pathname;
const shipped = join(root, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(shipped)) {
  throw new Error("entry.png is not in the repository root; run compose_poster.py first");
}

mkdirSync(targetDir, { recursive: true });
const target = join(targetDir, "entry.png");
copyFileSync(shipped, target);
console.log(`copied entry.png to ${target}`);
