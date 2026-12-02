// SPDX-License-Identifier: GPL-3.0-only
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {decode,request,prefix} from '../companion/status.mjs';
const packet=Uint8Array.from([...prefix,0x76,1,2,1,0,3,0,0,0,1,3,0,0,118,3,5,7,0,12,...Array.from('INIT SAW        ',c=>c.charCodeAt(0)),6,89,0xf7]);
assert.equal(packet.length,44);
assert.equal(decode(packet).sequence,130);
assert.equal(decode(packet).build,857);
assert.equal(decode(packet).transport,'Clock lost');
assert.equal(decode(packet).patch,'INIT SAW');
assert.deepEqual([...request(130)],[...prefix,0x75,1,2,0xf7]);
for(const i of [0,6,9,10,13,15,16,20,22,43]){const broken=packet.slice();broken[i]=127;assert.equal(decode(broken),null);}
assert.equal(decode(packet.slice(1)),null);
for(let model=0;model<3;model++){packet[10]=model;assert.ok(decode(packet));}
if(process.argv[2]) { const live=decode(readFileSync(process.argv[2])); assert.ok(live); assert.equal(live.build,857); console.log('PASS: decoded real C adapter status for '+live.model); }
console.log('PASS: status framing, model/state bounds, build, sequence, patch and malformed packets');
