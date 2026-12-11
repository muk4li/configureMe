import { NextResponse, type NextRequest } from "next/server";
import { createManjaroPreview, manjaroSelectionSchema } from "@/lib/manjaro-preview";
import { isPublicOriginAllowed, PublicInputError, readPublicJson } from "@/lib/public-request";
import { isPublicPlanRateLimited } from "@/lib/public-rate-limit";

export const runtime = "nodejs";
let activeRequests = 0;
const headers = { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" };
const error = (message: string, status: number) => NextResponse.json({ error: message }, { status, headers });

export async function POST(request: NextRequest) {
  if (!isPublicOriginAllowed(request, request.nextUrl.origin)) return error("Invalid request origin.", 403);
  if (isPublicPlanRateLimited()) return error("Too many preview requests.", 429);
  if (activeRequests >= 4) return error("Preview capacity reached.", 503);
  activeRequests++;
  try {
    const selection = manjaroSelectionSchema.safeParse(await readPublicJson(request, 2048));
    if (!selection.success || !selection.data.packageIds.length) return error("Invalid Manjaro selection.", 400);
    return NextResponse.json(createManjaroPreview(selection.data), { headers });
  } catch (exception) {
    if (exception instanceof PublicInputError) return error(exception.message, exception.status);
    return error("The preview could not be validated.", 500);
  } finally { activeRequests--; }
}
