// Evaluate the pinned service selection, excluding all alternate poses and loose studies.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const source=path.join(__dirname,'../../viewer');
const read=f=>fs.readFileSync(path.join(source,f),'utf8');
const context=vm.createContext({document:{getElementById:()=>({add(){},value:''}),querySelector:()=>({})}, Option:function(){},console});
for(const m of read('index.html').matchAll(/src="([^"?]+)\?/g)){
 const f=m[1];
 if(f==='app.js')break;
 vm.runInContext(read(f),context,{filename:f});
}
const app=read('app.js');
const result=vm.runInContext(app.slice(0,app.indexOf('const views={'))+
 '\n JSON.stringify(catalog.filter(assembled).map(({key,name,group,row,number,lo,span})=>({key,name,group,row,number,lo,span})),null,1)',context);
const dir=path.join(__dirname,'../../build');
fs.mkdirSync(dir,{recursive:true});
fs.writeFileSync(path.join(dir,'step-installed.json'),result+'\n');
console.log('Installed occurrences',JSON.parse(result).length);
