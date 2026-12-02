// Local opt-in WAV export for RON. No cloud API and no voice cloning.
import {execFile} from 'node:child_process';
import {promisify} from 'node:util';
import {mkdtemp,open,stat,link,rm} from 'node:fs/promises';
import {dirname,join,resolve,extname} from 'node:path';
import {pathToFileURL} from 'node:url';
const run=promisify(execFile);
export async function exportFrenchVoice({text,output,runner=run}={}){
 if(typeof text!=='string'||!text.trim()||text.length>3000||text.includes('\0'))throw Error('Invalid text');
 if(typeof output!=='string'||extname(output).toLowerCase()!=='.wav')throw Error('WAV output required');
 const target=resolve(output),temp=await mkdtemp(join(dirname(target),'.ron-voice-'));
 const file=join(temp,'voice.wav');
 try{
  // Explicit local installed executable, no shell; offline cache only.
  await runner('pocket-tts',['generate','--language','french','--voice','estelle','--text='+text,'--output-path',file],{
    shell:false,timeout:180000,maxBuffer:1024*1024,windowsHide:true,
    env:{...process.env,HF_HUB_OFFLINE:'1',HF_HUB_DISABLE_TELEMETRY:'1',DO_NOT_TRACK:'1'}
  });
  const info=await stat(file);
  if(!info.isFile()||info.size<44||info.size>64*1024*1024)throw Error('Invalid WAV size');
  const fd=await open(file,'r');
  try{
   const header=Buffer.alloc(12);
   const {bytesRead}=await fd.read(header,0,12,0);
   if(bytesRead!==12||header.toString('ascii',0,4)!=='RIFF'||header.toString('ascii',8,12)!=='WAVE')throw Error('Invalid WAV header');
  }finally{await fd.close();}
  // Same-directory hard link fails if destination already exists. Never overwrite.
  await link(file,target);
  return {output:target,bytes:info.size,engine:'pocket-tts',voice:'estelle',language:'french',audioVerified:false};
 }finally{await rm(temp,{recursive:true,force:true});}
}
async function main(){
 const [output]=process.argv.slice(2);
 if(process.argv.length!==3||!output){console.error('Usage: node ron-tools/pocket-voice.mjs output.wav < text.txt');process.exitCode=2;return;}
 try{
  const chunks=[];let bytes=0;
  for await(const chunk of process.stdin){bytes+=chunk.length;if(bytes>12000)throw Error('Input limit');chunks.push(chunk);}
  const result=await exportFrenchVoice({text:Buffer.concat(chunks).toString('utf8'),output});
  console.log(JSON.stringify(result));
 }catch{console.error('Export impossible. Vérifier Pocket TTS, le cache français, le dossier et le fichier de sortie (non existant).');process.exitCode=1;}
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url)await main();
