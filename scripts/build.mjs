// Copies the static site into dist/ (output directory: dist). No dependencies, no compilation.
// The repository root is itself publishable (Hostinger can serve it directly); dist/ is for hosts that need a build step.
import { rmSync, mkdirSync, cpSync, existsSync, readdirSync } from "node:fs";

const OUT = "dist";
const SKIP = new Set([".git", "node_modules", "dist", "scripts", "README.md", "package.json", "package-lock.json", ".gitignore"]);

rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT);
for (const entry of readdirSync(".")) {
  if (SKIP.has(entry)) continue;
  cpSync(entry, `${OUT}/${entry}`, { recursive: true });
}
if (!existsSync(`${OUT}/index.html`)) {
  console.error("Build failed: index.html missing from dist/");
  process.exit(1);
}
console.log("Built dist/ for static hosting.");
