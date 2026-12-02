import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,writeFile,readFile,rm,readdir} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {exportFrenchVoice} from '../ron-tools/pocket-voice.mjs';
function wave(){
 const b=Buffer.alloc(46);b.write('RIFF',0);b.writeUInt32LE(38,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(24000,24);b.writeUInt32LE(48000,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(2,40);return b;
}
test('local offline fixed voice, no shell, output preserved',async()=>{
 const folder=await mkdtemp(join(tmpdir(),'ron-tts-test-')),output=join(folder,'out.wav');
 try{
 const runner=async(cmd,args,options)=>{assert.equal(cmd,'pocket-tts');assert.equal(options.shell,false);assert.equal(options.env.HF_HUB_OFFLINE,'1');assert.deepEqual(args.slice(0,6),['generate','--language','french','--voice','estelle','--text=Bonjour; test']);await writeFile(args.at(-1),wave());};
 const result=await exportFrenchVoice({text:'Bonjour; test',output,runner});
 assert.equal(result.bytes,46);assert.deepEqual(await readFile(output),wave());
 await assert.rejects(exportFrenchVoice({text:'Bonjour; test',output,runner}),{code:'EEXIST'});
 assert.deepEqual(await readdir(folder),['out.wav']);
 }finally{await rm(folder,{recursive:true,force:true});}
});
test('reject invalid input and malformed output, cleanup',async()=>{
 const folder=await mkdtemp(join(tmpdir(),'ron-tts-test-')),output=join(folder,'out.wav');
 try{
 await assert.rejects(exportFrenchVoice({text:'',output}));
 await assert.rejects(exportFrenchVoice({text:'Bonjour',output:join(folder,'x.mp3')}));
 await assert.rejects(exportFrenchVoice({text:'Bonjour',output,runner:async(_cmd,args)=>writeFile(args.at(-1),Buffer.alloc(50))}),/header/);
 assert.deepEqual(await readdir(folder),[]);
 }finally{await rm(folder,{recursive:true,force:true});}
});
