import { z } from "zod";
import catalog from "../../linux/manjaro/catalog.json";

export const manjaroCatalog = catalog;
const ids = new Set(catalog.packages.map(item => item.id));
export const manjaroSelectionSchema = z.object({
  packageIds: z.array(z.string().max(64)).max(catalog.packages.length)
    .refine(items => new Set(items).size === items.length && items.every(id => ids.has(id))),
}).strict();

export function createManjaroPreview(input: unknown) {
  const selection = manjaroSelectionSchema.parse(input);
  if (!selection.packageIds.length) throw new Error("Empty selection");
  return {
    formatId: "configureme/manjaro-preview",
    schemaVersion: 1,
    executable: false,
    catalogRevision: catalog.revision,
    target: { os: "manjaro", architecture: "x86_64" },
    packageIds: [...selection.packageIds].sort(),
  } as const;
}
