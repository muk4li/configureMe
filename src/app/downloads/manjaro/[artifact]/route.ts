import { readFile } from "node:fs/promises";
import { NextResponse } from "next/server";
import { pilotArtifactNames, pilotArtifactPath, pilotArchive, pilotDownloadsPublished } from "@/lib/manjaro-download";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export async function GET(_request: Request, { params }: { params: Promise<{ artifact: string }> }) {
  const { artifact } = await params;
  if (!pilotArtifactNames.includes(artifact) || !pilotDownloadsPublished()) return new NextResponse(null, { status: 404 });
  try {
    const data = await readFile(pilotArtifactPath(artifact));
    if (data.length === 0 || data.length > 4_000_000) return new NextResponse(null, { status: 404 });
    return new NextResponse(new Uint8Array(data), { headers: {
      "Content-Type": artifact === pilotArchive ? "application/gzip" : "application/octet-stream",
      "Content-Disposition": 'attachment; filename="' + artifact + '"',
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    } });
  } catch {
    return new NextResponse(null, { status: 404 });
  }
}
