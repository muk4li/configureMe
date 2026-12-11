import Link from "next/link";
import { ManjaroConfigurator } from "@/components/manjaro-configurator";

export default function ManjaroPage() {
  return <main className="landing public-landing">
    <header className="public-header"><Link className="brand" href="/">configureMe</Link><Link className="button button-quiet" href="/">Windows configurator</Link></header>
    <ManjaroConfigurator />
  </main>;
}
