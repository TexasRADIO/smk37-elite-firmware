// SPDX-License-Identifier: GPL-3.0-only
export const prefix = [0xf0, 0, 0x22, 0x24, 0x35, 5];
// Names correspond to board/layer_rhythms.inc and enum tg_parameter; no sound data.
export const rhythms = ['CUSTOM','HANAN WHITE','HANAN YELLOW','HANAN RED','HANAN GREEN','CUMBIA BANQUENA','BARRANQUILLA','CUMBIA SOLEDAD','TUMBAO 1','TUMBAO 2','MARTILLO','BOLERO','MERENGUE A','MERENGUE B','MERENGUE VAR','CR CONGA','CR SAMBA 1','CR SAMBA 2','CR MAMBO','CR CHA CHA','CR RUMBA A','CR RUMBA B','CR BEGUINE'];
export const controls = ['Saw','Pulse','Sub','Noise','Cutoff','Resonance','Envelope amount','Tracking','Attack','Decay','Sustain','Release','Pulse width','PWM','LFO rate','Filter LFO','Glide','Vibrato','Delay','Reverb','Pitch bend','Filter bend','Pitch modulation','Filter modulation'];
export function request(sequence) {
  return Uint8Array.from([...prefix, 0x75, (sequence >> 7) & 127, sequence & 127, 0xf7]);
}
export function decode(bytes) {
  if (bytes.length !== 44 || !prefix.every((v, i) => bytes[i] === v) ||
      bytes[6] !== 0x76 || bytes[9] !== 1 || bytes[43] !== 0xf7 ||
      Array.from(bytes.slice(1, -1)).some(v => v > 127) ||
      bytes[10] > 2 || bytes[13] > 4 || bytes[15] > 1 || bytes[16] > 3 || bytes[20] > 3 || bytes[22] > 7) return null;
  return {
    sequence: bytes[7] * 128 + bytes[8], model: ['Elite', 'Pro', 'MKE-P37'][bytes[10]],
    percussion: !!(bytes[11] & 1), mounted: !!(bytes[11] & 2), page: bytes[12],
    instrument: ['Telegram 101', 'Dillo 303', '808', 'Band', '727 / Latin'][bytes[13]],
    keyboard: bytes[14] ? 'Dillo 303' : 'Telegram 101',
    clock: bytes[15] ? 'USB' : 'Internal',
    transport: bytes[15] ? ['Stopped', 'Waiting', 'Playing', 'Clock lost'][bytes[16]] : bytes[17] ? 'Playing' : 'Stopped',
    tempo: bytes[18] * 128 + bytes[19], motion: ['Off', 'Armed', 'Recording', 'Looping'][bytes[20]],
    motionTarget: bytes[21], layer: ['Not supported', 'Kit not loaded', 'Off', 'Muted', 'Ready', 'Playing', 'Next bar', 'Clock lost'][bytes[22]],
    scene: bytes[23], rhythm: bytes[24],
    patch: String.fromCharCode(...bytes.slice(25, 41)).trim(), build: bytes[41] * 128 + bytes[42]
  };
}
