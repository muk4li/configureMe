import { describe, expect, it, vi } from "vitest";
import { GET } from "../src/app/downloads/manjaro/[artifact]/route";

describe("pilot download default gate", () => {
  it("denies fixed and arbitrary names without approval", async () => {
    vi.stubEnv("CONFIGUREME_MANJARO_PILOT_PUBLISHED", "0");
    try {
      for (const artifact of ["configureme-manjaro-pilot-v1.tar.gz", "configureme-manjaro-pilot-v1.tar.gz.sig", "../package.json"]) {
        expect((await GET(new Request("http://localhost"), { params: Promise.resolve({ artifact }) })).status).toBe(404);
      }
    } finally { vi.unstubAllEnvs(); }
  });
});
