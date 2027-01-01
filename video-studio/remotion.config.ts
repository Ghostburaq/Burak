import {existsSync} from 'node:fs';
import {Config} from '@remotion/cli/config';

Config.setOverwriteOutput(true);
Config.setVideoImageFormat('jpeg');
Config.setChromiumOpenGlRenderer('swangle'); // WebGL ohne Grafikkarte, fuer Three.js
// In der Cloud ist Chromium vorinstalliert, lokal laedt Remotion selbst eins.
const shell = process.env.REMOTION_BROWSER ?? '/opt/pw-browsers/chromium_headless_shell';
if (existsSync(shell)) Config.setBrowserExecutable(shell);
