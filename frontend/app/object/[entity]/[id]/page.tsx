import { AIChatPanel } from "@/components/AIChatPanel";
import { NearbyObjects } from "@/components/NearbyObjects";
import { ObjectHeader } from "@/components/ObjectHeader";

export default function ObjectPage({
  params,
}: {
  params: Promise<{ entity: string; id: string }>;
}) {
  return (
    <div className="mx-auto grid max-w-6xl gap-6 px-4 py-10 sm:px-6 lg:grid-cols-[minmax(0,1fr)_22rem] lg:px-8">
      <div className="space-y-6">
        <ObjectHeader params={params} />
        <NearbyObjects params={params} />
      </div>
      <AIChatPanel params={params} />
    </div>
  );
}
