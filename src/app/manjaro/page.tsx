import Link from "next/link";
import { pilotDownloadsPublished } from "@/lib/manjaro-download";
import { ManjaroConfigurator } from "@/components/manjaro-configurator";

export const dynamic = "force-dynamic";
export default function ManjaroPage() {
  const published = pilotDownloadsPublished();
  return <main className="landing public-landing">
    <header className="public-header"><Link className="brand" href="/">configureMe</Link><Link className="button button-quiet" href="/">Windows configurator</Link></header>
    <ManjaroConfigurator bundleAvailable={published} />
  </main>;
}
