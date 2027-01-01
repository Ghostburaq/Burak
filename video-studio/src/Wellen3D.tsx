import {ThreeCanvas} from '@remotion/three';
import {useMemo} from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import * as THREE from 'three';

const WELLEN = [
  {n: 1, a: 1, farbe: '#4DA3FF', z: -1.6},
  {n: 5, a: 1 / 5, farbe: '#FFB020', z: 0},
  {n: 7, a: 1 / 7, farbe: '#FF5A4F', z: 1.6},
];

const Welle = ({n, a, farbe, z, phase}: (typeof WELLEN)[number] & {phase: number}) => {
  const geo = useMemo(() => {
    const punkte = Array.from({length: 320}, (_, i) => {
      const x = (i / 319) * 7 - 3.5;
      return new THREE.Vector3(x, 1.3 * a * Math.sin(n * ((x / 3.5) * Math.PI - phase)), 0);
    });
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(punkte), 640, 0.055, 12);
  }, [n, a, phase]);
  return (
    <mesh geometry={geo} position={[0, 0, z]}>
      <meshStandardMaterial color={farbe} emissive={farbe} emissiveIntensity={0.45} roughness={0.3} />
    </mesh>
  );
};

export const Wellen3D = () => {
  const frame = useCurrentFrame();
  const {width, height, durationInFrames} = useVideoConfig();
  const dreh = interpolate(frame, [0, durationInFrames], [-0.75, 0.35]);
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 50, position: [0, 5.2, 17.5]}}>
      <ambientLight intensity={0.5} />
      <directionalLight position={[4, 8, 6]} intensity={2} />
      <group rotation={[0.1, dreh, 0]}>
        <gridHelper args={[9, 18, '#2B3644', '#18202A']} position={[0, -1.7, 0]} />
        {WELLEN.map((w) => (
          <Welle key={w.n} {...w} phase={frame * 0.06} />
        ))}
      </group>
    </ThreeCanvas>
  );
};
