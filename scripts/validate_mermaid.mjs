// 产品方案工作流 Mermaid 校验脚本。用法：node scripts/validate_mermaid.mjs [--deps 依赖目录] [--require erDiagram,stateDiagram-v2] 文档.md
// Validate actual Mermaid blocks. Exit 0 only after at least one block parsed.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const args=process.argv.slice(2);
let documentPath, depsDirectory, required=[];
function stop(message,code=2){console.error(message);process.exit(code);}
for(let i=0;i<args.length;i++){
  if(args[i]==='--deps'){
    if(!args[i+1]||args[i+1].startsWith('--'))stop('Missing --deps directory');
    depsDirectory=path.resolve(args[++i]);
  }else if(args[i]==='--require'){
    if(!args[i+1]||args[i+1].startsWith('--'))stop('Missing --require diagram types');
    required=args[++i].split(',').map(s=>s.trim()).filter(Boolean);
  }else if(args[i].startsWith('-')||documentPath){stop('Usage: node validate_mermaid.mjs [--deps DIR] [--require erDiagram,stateDiagram-v2] DOCUMENT');}
  else documentPath=path.resolve(args[i]);
}
if(!documentPath)stop('A Markdown document is required');
let markdown;
try{markdown=fs.readFileSync(documentPath,'utf8');}catch(e){stop('Cannot read document: '+e.message);}
const blocks=[];
let opening=null,buffer=[];
for(const [index,line] of markdown.split(/\r?\n/).entries()){
  if(!opening){
    // Match raw fences with 0-3 leading spaces; blockquote/list container semantics are not parsed.
    const match=line.match(/^ {0,3}(`{3,}|~{3,})(.*)$/);
    if(match&&!(match[1][0]==='`'&&match[2].includes('`'))){
      opening={marker:match[1][0],length:match[1].length,line:index+1,mermaid:match[2].trim().toLowerCase()==='mermaid'};
      buffer=[];
    }
  }else{
    const close=line.match(/^ {0,3}(`{3,}|~{3,})[\t ]*$/);
    if(close&&close[1][0]===opening.marker&&close[1].length>=opening.length){
      if(opening.mermaid)blocks.push({line:opening.line,code:buffer.join('\n')});
      opening=null;
    }else if(opening.mermaid)buffer.push(line);
  }
}
if(opening)stop('Unclosed code fence at line '+opening.line+(opening.mermaid?' (Mermaid)':''));
if(blocks.length===0)stop('NOT VALIDATED: no Mermaid blocks found; zero coverage is not success');
for(const block of blocks){
  if(!block.code.trim())stop('Empty Mermaid block at line '+block.line);
  block.type=(block.code.split('\n').map(x=>x.trim()).find(x=>x&&!x.startsWith('%%'))||'').split(/[\s;]/)[0];
}
const missing=required.filter(type=>!blocks.some(b=>b.type===type));
if(missing.length)stop('NOT VALIDATED: missing required diagram types: '+missing.join(', '));

let mermaid;
try{
  const base=depsDirectory||path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const resolveDependency=createRequire(path.join(base,'package.json'));
  const {JSDOM}=await import(pathToFileURL(resolveDependency.resolve('jsdom')).href);
  const dom=new JSDOM('<!DOCTYPE html><html><body></body></html>',{pretendToBeVisual:true});
  globalThis.window=dom.window;globalThis.document=dom.window.document;
  globalThis.DOMParser=dom.window.DOMParser;globalThis.HTMLElement=dom.window.HTMLElement;
  try{Object.defineProperty(globalThis,'navigator',{value:dom.window.navigator,configurable:true});}catch{}
  mermaid=(await import(pathToFileURL(resolveDependency.resolve('mermaid')).href)).default;
  mermaid.initialize({startOnLoad:false});
}catch(e){stop('NOT VALIDATED: Mermaid/jsdom dependency unavailable. Use --deps with an isolated dependency directory. '+e.message);}
let failed=0;
for(const [index,block] of blocks.entries()){
  try{await mermaid.parse(block.code);console.log(`#${index+1} OK ${block.type} line ${block.line}`);}
  catch(e){failed++;console.error(`#${index+1} FAIL line ${block.line}: ${String(e.message||e).split('\n').slice(0,6).join('\n')}`);}
}
console.log(JSON.stringify({blocks:blocks.length,failed,validated:failed===0}));
process.exit(failed?1:0);
