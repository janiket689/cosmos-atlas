import { UniverseScene } from "@/components/explore/UniverseScene";

export default function ExplorePage() {
  return (
    <main className="min-h-[calc(100vh-73px)] bg-slate-950 text-white">
      <div className="flex h-[calc(100vh-73px)] flex-col">
        <div className="border-b border-white/10 px-4 py-4 sm:px-6 lg:px-8">
          <p className="text-sm font-medium uppercase tracking-[0.2em] text-teal-200">
            Explore Universe
          </p>
          <h1 className="mt-2 text-2xl font-semibold tracking-tight sm:text-3xl">
            Local 3D atlas
          </h1>
        </div>
        <UniverseScene />
      </div>
    </main>
  );
}
