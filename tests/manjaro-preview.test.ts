import { describe, expect, it } from "vitest";
import { createManjaroPreview, manjaroCatalog } from "@/lib/manjaro-preview";

describe("Manjaro planning", () => {
  it("exports deterministic non-executable selections", () => {
    expect(createManjaroPreview({ packageIds: ["git", "firefox"] })).toEqual({
      formatId: "configureme/manjaro-preview", schemaVersion: 1, executable: false,
      catalogRevision: "manjaro-preview-v2", target: { os: "manjaro", architecture: "x86_64" },
      packageIds: ["firefox", "git"],
    });
  });
  it("rejects unknown, duplicate, empty and executable selections", () => {
    for (const input of [{ packageIds: [] }, { packageIds: ["unknown"] },
      { packageIds: ["git", "git"] }, { packageIds: ["git"], command: "pacman" },
      { packageIds: ["git"], executable: true }]) {
      expect(() => createManjaroPreview(input)).toThrow();
    }
  });
  it("includes the workstation requirements", () => {
    const ids = manjaroCatalog.profiles.find(p => p.id === "developer")!.packageIds;
    expect(ids).toEqual(expect.arrayContaining(["python", "node-24", "node-26", "npm", "tailscale", "vscode"]));
    expect(() => createManjaroPreview({ packageIds: ids })).not.toThrow();
  });
});
