import { existsSync } from "node:fs";
import path from "node:path";

export const pilotArchive = "configureme-manjaro-pilot-v1.tar.gz";
export const pilotSignature = pilotArchive + ".sig";
export const pilotArtifactNames = [pilotArchive, pilotSignature];
export function pilotArtifactPath(name: string) {
  return path.join(process.cwd(), "manjaro-downloads", name);
}
export function pilotDownloadsPublished() {
  return process.env.CONFIGUREME_MANJARO_PILOT_PUBLISHED === "1" &&
    pilotArtifactNames.every(name => existsSync(pilotArtifactPath(name)));
}
