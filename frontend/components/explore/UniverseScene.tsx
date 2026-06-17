"use client";

import { OrbitControls, Stars } from "@react-three/drei";
import { Canvas } from "@react-three/fiber";
import { useQuery } from "@tanstack/react-query";
import { searchObjects } from "@/lib/api";
import { ExploreObject, SpaceObject } from "./SpaceObject";

const FALLBACK_OBJECTS: ExploreObject[] = [
  { name: "Sun", entity_type: "star", x: 0, y: 0, z: 0 },
  { name: "Earth", entity_type: "planet", x: 10, y: 0, z: 0 },
  { name: "Mars", entity_type: "planet", x: 15, y: 0, z: 0 },
];

function mapSearchResults(results: Awaited<ReturnType<typeof searchObjects>>) {
  return results.slice(0, 24).map((result, index) => {
    const angle = (index / Math.max(results.length, 1)) * Math.PI * 2;
    const radius = result.entity_type === "star" ? 4 + index : 7 + index * 1.6;

    return {
      id: result.id,
      name: result.name,
      entity_type: result.entity_type,
      x: Math.cos(angle) * radius,
      y: result.entity_type === "galaxy" ? 2 : 0,
      z: Math.sin(angle) * radius,
    };
  });
}

export function UniverseScene() {
  const { data, isError, isLoading } = useQuery({
    queryKey: ["explore-search"],
    queryFn: async () => {
      const results = await searchObjects("");
      return mapSearchResults(results);
    },
    retry: false,
  });
  const objects = data?.length ? data : FALLBACK_OBJECTS;

  return (
    <section className="relative min-h-0 flex-1 bg-slate-950">
      <Canvas
        camera={{ position: [0, 12, 24], fov: 55 }}
        className="h-full w-full"
        gl={{ antialias: true }}
      >
        <color attach="background" args={["#020617"]} />
        <ambientLight intensity={0.45} />
        <pointLight position={[0, 12, 10]} intensity={85} color="#ffffff" />
        <Stars
          radius={80}
          depth={45}
          count={2600}
          factor={4}
          saturation={0}
          fade
          speed={0}
        />
        {objects.map((object) => (
          <SpaceObject
            key={`${object.entity_type}-${object.id ?? object.name}`}
            object={object}
          />
        ))}
        <OrbitControls enablePan enableRotate enableZoom makeDefault />
      </Canvas>
      <div className="pointer-events-none absolute left-4 top-4 max-w-xs rounded-lg border border-white/10 bg-slate-950/80 p-4 text-sm text-slate-200 shadow-xl backdrop-blur">
        {isLoading ? "Loading atlas objects..." : null}
        {isError ? "Using starter objects while the backend is unavailable." : null}
        {!isLoading && !isError ? "Hover objects for labels. Click database objects to open details." : null}
      </div>
    </section>
  );
}
