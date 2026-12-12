import { test, expect } from "@playwright/test";
import { readFile } from "node:fs/promises";

test("public Manjaro profile, overrides and non-executable export", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("link", { name: "Manjaro Linux · workstation preview" }).click();
  await expect(page.getByTestId("manjaro-configurator")).toHaveAttribute("data-ready", "true");
  await expect(page.getByRole("checkbox", { name: /Node.js 24/ })).toBeChecked();
  await expect(page.getByRole("checkbox", { name: /Node.js 26/ })).toBeChecked();
  await page.getByRole("checkbox", { name: /VLC/ }).uncheck();
  await page.reload();
  await expect(page.getByTestId("manjaro-configurator")).toHaveAttribute("data-ready", "true");
  await expect(page.getByRole("checkbox", { name: /VLC/ })).not.toBeChecked();
  const result = page.waitForEvent("download");
  await page.getByRole("button", { name: "Export Manjaro preview JSON" }).click();
  const download = await result;
  const plan = JSON.parse(await readFile((await download.path())!, "utf8"));
  expect(plan.executable).toBe(false);
  expect(plan.packageIds).toContain("node-24");
  expect(plan.packageIds).not.toContain("vlc");
});
test("rejects invalid anonymous Manjaro request", async ({ request }) => {
  expect((await request.post("/api/public/manjaro", { headers: { origin: "https://evil.invalid" },
    data: { packageIds: ["git"] } })).status()).toBe(403);
  expect((await request.post("/api/public/manjaro", { headers: { origin: "http://127.0.0.1:3100" },
    data: { packageIds: ["git"], command: "pacman" } })).status()).toBe(400);
});

test("unsigned public preview has no executable download link", async ({ page }) => {
  await page.goto("/manjaro");
  await expect(page.getByText("Executable download is not released.", { exact: false })).toBeVisible();
  await expect(page.getByRole("link", { name: "Download signed pilot bundle" })).toHaveCount(0);
});
