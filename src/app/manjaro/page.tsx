import Link from "next/link";
import { existsSync } from "node:fs";
import path from "node:path";
import { ManjaroConfigurator } from "@/components/manjaro-configurator";

export const dynamic = "force-dynamic";
export default function ManjaroPage() {
  const bundle = path.join(process.cwd(), "public", "downloads", "manjaro", "configureme-manjaro-pilot-v1.tar.gz");
  const published = process.env.CONFIGUREME_MANJARO_PILOT_PUBLISHED === "1" &&
    existsSync(bundle) && existsSync(bundle + ".sig");
  return <main className="landing public-landing">
    <header className="public-header"><Link className="brand" href="/">configureMe</Link><Link className="button button-quiet" href="/">Windows configurator</Link></header>
    <ManjaroConfigurator bundleAvailable={published} />
  </main>;
}
