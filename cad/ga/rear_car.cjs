// Run at the project root to capture the actual service-view membership.
const fs=require('fs'),vm=require('vm');
const ctx=vm.createContext({document:{getElementById:()=>({add(){}}),querySelector:()=>({})},Option:function(){},console});
for(const [,f] of fs.readFileSync('viewer/index.html','utf8').matchAll(/<script src="([^"?]+)\?/g)){
 let s=fs.readFileSync('viewer/'+f,'utf8')
 if(f==='app.js')s=s.split('const serviceStudies=')[0];
 vm.runInContext(s,ctx,{filename:f});
}
const info=vm.runInContext('catalog.filter(assembled).map(o=>[o.key,o.group,o.lo,o.span,cabinPose[o.key]||[0]])',ctx);
if(info.length!==1782)throw Error('Recheck the car snapshot');
fs.writeFileSync('build/rearservice.json',JSON.stringify(info));
