"use client";

import { Html } from "@react-three/drei";
import { ThreeEvent } from "@react-three/fiber";
import { useRouter } from "next/navigation";
import { useState } from "react";

export interface ExploreObject {
  id?: string;
  name: string;
  entity_type: string;
  x: number;
  y: number;
  z: number;
}

interface SpaceObjectProps {
  object: ExploreObject;
}

export function SpaceObject({ object }: SpaceObjectProps) {
  const router = useRouter();
  const [isHovered, setIsHovered] = useState(false);
  const isStar = object.entity_type === "star";
  const radius = isStar ? 1.15 : 0.58;
  const color = isStar ? "#facc15" : "#38bdf8";
  const highlightColor = isStar ? "#fde68a" : "#99f6e4";

  function handleClick(event: ThreeEvent<MouseEvent>) {
    event.stopPropagation();

    if (object.id) {
      router.push(`/object/${object.entity_type}/${object.id}`);
    }
  }

  return (
    <group position={[object.x, object.y, object.z]}>
      <mesh
        onClick={handleClick}
        onPointerOver={(event) => {
          event.stopPropagation();
          setIsHovered(true);
          document.body.style.cursor = object.id ? "pointer" : "default";
        }}
        onPointerOut={() => {
          setIsHovered(false);
          document.body.style.cursor = "default";
        }}
        scale={isHovered ? 1.18 : 1}
      >
        <sphereGeometry args={[radius, 48, 48]} />
        <meshStandardMaterial
          color={isHovered ? highlightColor : color}
          emissive={isStar ? color : "#020617"}
          emissiveIntensity={isStar ? 0.6 : 0.08}
          roughness={0.45}
        />
      </mesh>
      <Html center distanceFactor={10} position={[0, radius + 0.55, 0]}>
        <div className="pointer-events-none whitespace-nowrap rounded-md border border-white/10 bg-slate-950/85 px-2.5 py-1 text-xs font-medium text-white shadow-lg">
          {object.name}
        </div>
      </Html>
      {isHovered ? (
        <Html center distanceFactor={8} position={[0, -radius - 0.7, 0]}>
          <div className="pointer-events-none whitespace-nowrap rounded-md bg-teal-400 px-2 py-1 text-xs font-semibold text-slate-950">
            {object.id ? `Open ${object.name}` : object.entity_type}
          </div>
        </Html>
      ) : null}
    </group>
  );
}
