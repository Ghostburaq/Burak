import {Composition} from 'remotion';
import {Netzqualitaet, DAUER} from './Netzqualitaet';

export const Root = () => (
  <Composition id="Netzqualitaet" component={Netzqualitaet} durationInFrames={DAUER} fps={30} width={1080} height={1920} />
);
