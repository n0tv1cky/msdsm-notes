// Usage: node drive_meta.mjs <driveFileId>
// Prints {"size": bytes, "seconds": n|null} for one recording on the personal
// Drive. Seconds is null while Drive is still processing the video.
import { createRequire } from "node:module";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(here, "../../zoom-recordings/package.json"));
const { google } = require("googleapis");
const token = path.join(os.homedir(), ".zoom-recordings-sync/personal-drive-token.json");
const auth = google.auth.fromJSON(JSON.parse(fs.readFileSync(token, "utf8")));
auth.scopes = ["https://www.googleapis.com/auth/drive"];
const { data } = await google.drive({ version: "v3", auth }).files.get(
  { fileId: process.argv[2], fields: "size,videoMediaMetadata(durationMillis)", supportsAllDrives: true },
  { timeout: 60000 });
const ms = data.videoMediaMetadata?.durationMillis;
console.log(JSON.stringify({ size: Number(data.size ?? 0), seconds: ms ? Number(ms) / 1000 : null }));
