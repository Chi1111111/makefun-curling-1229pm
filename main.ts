import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here: string = dirname(fileURLToPath(import.meta.url));
const outputDir: string = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

function requireFile(relativePath: string, minBytes: number): Buffer {
  const fullPath = join(here, relativePath);
  if (!existsSync(fullPath)) {
    throw new Error(`Missing required file: ${relativePath}`);
  }
  const data = readFileSync(fullPath);
  if (data.length < minBytes) {
    throw new Error(`File too small (${data.length} bytes): ${relativePath}`);
  }
  return data;
}

const gameHtml = requireFile("game/index.html", 4000).toString("utf8");
if (/https?:\/\//i.test(gameHtml)) {
  throw new Error("game/index.html must not contain network URLs");
}
for (const marker of ["<canvas", "Sweep", "Hammer", "End"]) {
  if (!gameHtml.includes(marker)) {
    throw new Error(`game/index.html is missing expected marker: ${marker}`);
  }
}

const screenshotNames: string[] = [
  "screenshots/1-aiming.png",
  "screenshots/2-sweeping.png",
  "screenshots/3-scoring.png",
];
for (const name of screenshotNames) {
  const png = requireFile(name, 5000);
  const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = signature.every((byte, index) => png[index] === byte);
  if (!isPng) {
    throw new Error(`Not a valid PNG file: ${name}`);
  }
}

// The official kit helper ships unmodified under vendor/; fail loudly if a
// packaging step ever drops it, rather than submitting an incomplete bundle.
requireFile("vendor/makefun-game.ts", 1000);

const dossier: string = [
  "Button & Brush — a complete original curling game in one HTML file.",
  "",
  "What it is:",
  "A top-down curling match on a horizontal sheet: red (you) versus yellow (AI),",
  "four stones per team in each of four ends, with the house and button at the far end.",
  "",
  "How to play (desktop keyboard + mouse):",
  "- Move the mouse to aim; the dashed line previews the delivery direction.",
  "- Arrow Up / Arrow Down (or the mouse wheel) set delivery power.",
  "- Press C, or click the Curl button, to choose clockwise or counter-clockwise curl.",
  "- Press Enter, or click Throw, to deliver the stone.",
  "- Hold Space, or hold the Sweep button, while your stone slides: sweeping",
  "  reduces friction so the stone travels farther, and leaves a visible brush trail.",
  "- Press R, or click Restart, to start a fresh match.",
  "",
  "Systems under the ice:",
  "- Stone physics with friction, curl that bends the path sideways as the stone slows,",
  "  simplified equal-mass stone-to-stone collisions, and stones removed when they",
  "  leave the sheet or pass the back line.",
  "- An AI opponent that guards the house, draws toward the button, or attempts a",
  "  takeout when your stone is sitting closest, with human-like aim error.",
  "- Real scoring: only the team with the stone closest to the button scores, one",
  "  point for each of its stones in the house that beats the opponent's best stone.",
  "- Hammer tracking: the hammer team throws last; scoring hands the hammer to the",
  "  other team, and a blank end keeps the hammer where it is.",
  "- HUD showing end number, hammer, match score, stones remaining, power and curl.",
  "",
  "Files: game/index.html is fully self-contained (inline CSS and JavaScript, no",
  "network requests). Screenshots show aiming, sweeping and end scoring.",
  "",
].join("\n");

mkdirSync(outputDir, { recursive: true });
writeFileSync(join(outputDir, "entry.txt"), dossier, "utf8");
console.log(dossier);
console.error(
  `Validated game/index.html (${statSync(join(here, "game/index.html")).size} bytes) ` +
    `and ${screenshotNames.length} PNG screenshots; wrote ${join(outputDir, "entry.txt")}.`,
);
