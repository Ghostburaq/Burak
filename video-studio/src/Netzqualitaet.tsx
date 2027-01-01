import {Video} from '@remotion/media';
import type {ReactNode} from 'react';
import {AbsoluteFill, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {Wellen3D} from './Wellen3D';

const HOOK = 75;
const MANIM = 165;
const DREI_D = 105;
const BLENDER = 105;
export const DAUER = HOOK + MANIM + DREI_D + BLENDER;

const AMBER = '#FFB020';

/** Blendet eine Szene weich ein. */
const Szene = ({children}: {children: ReactNode}) => {
  const opacity = interpolate(useCurrentFrame(), [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity}}>{children}</AbsoluteFill>;
};

/** Zeilen federn nacheinander ins Bild. Oben bleibt Platz fuer die TikTok-Leiste. */
const Titel = ({zeilen, top, groesse = 92}: {zeilen: {text: string; farbe?: string; ab?: number}[]; top: number; groesse?: number}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <div style={{position: 'absolute', top, left: 80, right: 80, fontSize: groesse, fontWeight: 800, lineHeight: 1.12, letterSpacing: '-0.02em'}}>
      {zeilen.map(({text, farbe = '#F2F4F7', ab = 0}) => {
        const p = spring({frame: frame - ab, fps, config: {damping: 200}, durationInFrames: 14});
        return (
          <div key={text} style={{color: farbe, opacity: p, transform: `translateY(${(1 - p) * 50}px)`}}>
            {text}
          </div>
        );
      })}
    </div>
  );
};

/** Laufender Sinus, der beim Hook in die verzerrte Form kippt. */
const HookWelle = () => {
  const frame = useCurrentFrame();
  const k = interpolate(frame, [32, 46], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const d = Array.from({length: 541}, (_, i) => {
    const t = (i / 540) * 4 * Math.PI - frame * 0.12;
    const y = Math.sin(t) - k * (Math.sin(5 * t) / 5 + Math.sin(7 * t) / 7);
    return `${i ? 'L' : 'M'}${i * 2} ${1250 - y * 190}`;
  }).join('');
  return (
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <path d={d} fill="none" stroke={k > 0.5 ? '#FF5A4F' : '#4DA3FF'} strokeWidth={14} strokeLinejoin="round" />
    </svg>
  );
};

export const Netzqualitaet = () => (
  <AbsoluteFill style={{backgroundColor: '#0B0F14', fontFamily: 'Inter, Helvetica, Arial, sans-serif'}}>
    <Sequence durationInFrames={HOOK} name="Hook (Remotion)">
      <HookWelle />
      <Titel top={360} groesse={90} zeilen={[{text: 'Strom ist ein Sinus.', ab: -14}, {text: 'Im Lehrbuch.', farbe: AMBER, ab: 30}]} />
    </Sequence>
    <Sequence from={HOOK} durationInFrames={MANIM} name="Formel (Manim)">
      <Szene>
        <Video src={staticFile('manim.mp4')} muted />
      </Szene>
    </Sequence>
    <Sequence from={HOOK + MANIM} durationInFrames={DREI_D} name="Zerlegung (Three.js)">
      <Szene>
        <Wellen3D />
        <Titel top={300} groesse={80} zeilen={[{text: 'Eine Messung trennt,'}, {text: 'was sich überlagert.', farbe: AMBER, ab: 10}]} />
      </Szene>
    </Sequence>
    <Sequence from={HOOK + MANIM + DREI_D} durationInFrames={BLENDER} name="Container (Blender)">
      <Szene>
        <Video src={staticFile('blender.mp4')} muted style={{width: '100%', height: '100%'}} />
        <Titel top={300} zeilen={[{text: 'Erst messen.'}, {text: 'Dann auslegen.', farbe: AMBER, ab: 20}]} />
        <div style={{position: 'absolute', bottom: 420, left: 80, fontSize: 54, fontWeight: 800, letterSpacing: '0.3em', color: '#F2F4F7'}}>NEXA</div>
      </Szene>
    </Sequence>
  </AbsoluteFill>
);
