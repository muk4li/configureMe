"use client";

import { useState, useSyncExternalStore } from "react";
import { createManjaroPreview, manjaroCatalog, manjaroSelectionSchema } from "@/lib/manjaro-preview";

const key = "configureme:manjaro-selection:v2";
const initial = { ids: [...manjaroCatalog.profiles[2].packageIds], ready: false, note: "" };
let current = initial;
const listeners = new Set<() => void>();
function subscribe(listener: () => void) {
  listeners.add(listener);
  if (!current.ready) {
    let ids = initial.ids;
    let note = "";
    try {
      const raw = sessionStorage.getItem(key);
      if (raw) {
        const parsed = manjaroSelectionSchema.safeParse(JSON.parse(raw));
        if (parsed.success) ids = parsed.data.packageIds;
        else note = "Saved selection was invalid and has been discarded.";
      }
    } catch { note = "Saved selection could not be restored."; }
    current = { ids, ready: true, note };
    listener();
  }
  return () => { listeners.delete(listener); };
}
function save(ids: string[]) {
  let note = "";
  try { sessionStorage.setItem(key, JSON.stringify({ packageIds: ids })); }
  catch { note = "Storage unavailable; changes stay in this tab until reload."; }
  current = { ids, ready: true, note };
  listeners.forEach(listener => listener());
}

export function ManjaroConfigurator({ bundleAvailable = false }: { bundleAvailable?: boolean }) {
  const { ids: selected, ready, note } = useSyncExternalStore(subscribe, () => current, () => initial);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  async function download() {
    setBusy(true);
    setMessage("");
    try {
      const input = { packageIds: selected };
      const expected = createManjaroPreview(input);
      const response = await fetch("/api/public/manjaro", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify(input),
      });
      if (!response.ok) throw new Error("Preview validation failed (HTTP " + response.status + ").");
      const plan = await response.json();
      if (JSON.stringify(plan) !== JSON.stringify(expected)) throw new Error("Unexpected preview response.");
      if (JSON.stringify(current.ids) !== JSON.stringify(selected)) throw new Error("Selection changed; please retry.");
      const url = URL.createObjectURL(new Blob([JSON.stringify(plan, null, 2) + "\n"], { type: "application/json" }));
      const anchor = document.createElement("a");
      anchor.href = url;
      anchor.download = "configureme-manjaro-preview.json";
      document.body.appendChild(anchor);
      anchor.click();
      anchor.remove();
      window.setTimeout(() => URL.revokeObjectURL(url), 1000);
      setMessage("Server validated. Downloaded a non-executable preview.");
    } catch (exception) {
      setMessage(exception instanceof Error ? exception.message : "Download failed.");
    } finally { setBusy(false); }
  }
  return <section className="linux-bundle" data-testid="manjaro-configurator" data-ready={ready}>
    <h1>Manjaro workstation</h1>
    <p>Choose a starting profile and customize your packages. Plan your Manjaro x86_64 developer workstation. Installation runs locally after review; package availability depends on your Manjaro branch.</p>
    <fieldset disabled={busy || !ready}>
      <legend>Starting profile</legend>
      <p>Applying a profile replaces this selection. You can then change individual packages.</p>
      {manjaroCatalog.profiles.map(profile => <button key={profile.id} type="button" className="button button-quiet" onClick={() => { save([...profile.packageIds]); setMessage(""); }}>{profile.name}</button>)}
    </fieldset>
    <fieldset disabled={busy || !ready}>
      <legend>Customize packages</legend>
      {manjaroCatalog.packages.map(item => <label key={item.id} className="linux-step">
        <input type="checkbox" checked={selected.includes(item.id)} onChange={event => {
          save(event.target.checked ? [...selected, item.id] : selected.filter(id => id !== item.id));
          setMessage("");
        }} />
        <span>{item.name}<small>{item.pacmanNames.length ? item.pacmanNames.join(" / ") : "Node/npm: isolated user-level version manager; npm follows Node"}</small></span>
      </label>)}
    </fieldset>
    <p>{selected.length} selected. No automatic installation, AUR, package removal, VPN login, service activation or Docker group changes.</p>
    <button className="button button-primary" type="button" disabled={busy || !ready || selected.length === 0} onClick={download}>Export Manjaro preview JSON</button>
    <p role="status">{message || note}</p>
    <fieldset>
      <legend>Local setup · owner pilot</legend>
      {bundleAvailable ? <>
        <p>Download both files and verify the signature before extraction using the owner-approved key from a separate trusted channel. The default Developer plan is included. For your checkbox changes, use the JSON exported above.</p>
        <a className="button button-primary" href="/downloads/manjaro/configureme-manjaro-pilot-v1.tar.gz" download>Download signed pilot bundle</a>
        <a className="button button-quiet" href="/downloads/manjaro/configureme-manjaro-pilot-v1.tar.gz.sig" download>Download signature</a>
      </> : <p role="status">Executable download is not released. The selection JSON is available now; use only the separately authenticated owner-pilot bundle.</p>}
      <p>Read the <a href="https://github.com/muk4li/configureMe/blob/main/docs/manjaro-pilot.md">verification and local setup instructions</a>. Never run an unverified archive. The browser never authorizes installation.</p>
    </fieldset>
  </section>;
}
