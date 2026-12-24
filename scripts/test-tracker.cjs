// Offline smoke test for embedded data, selection logic, pagination and file links. Node 18+.
const fs=require('node:fs'), assert=require('node:assert/strict'), vm=require('node:vm');
const html=fs.readFileSync('BOM.html','utf8');
const elements={};
for(const [,id] of html.matchAll(/ id="([a-z]+)"/g)){
  elements[id]={value:id==='scope'?'work':'',innerHTML:'',add(){}};
}
const ctx={document:{getElementById:id=>elements[id]},Option:function(){},assert};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0]+[
  'assert(list.length>3000 && list.every(working))',
  "$('more').onclick();assert.equal(page,1);$('back').onclick();assert.equal(page,0)",
  "$('query').value='914-501-119-14';filter();assert.equal(list.length,1);assert.equal(list[0][0],'P297-53')",
  "assert($('body').innerHTML.includes('#page=297'));assert($('body').innerHTML.includes('cad/center.step'))",
  "$('reset').onclick();$('status').value='Study';filter();assert.equal(list.length,507)",
  "for(const id of ['P104-26','P105-05','P107-06','P107-28','P111-05','P111-25','P111-42'])assert(list.some(r=>r[0]===id&&r[11]==='cad/ga/Cooling.step'))",
  "for (const id of ['P096-05','P096-25','P096-27','P080-20','P096-63','P092-15','P092-30','P093-38','P093-56','P094-03','P094-05','P094-07'])assert(list.some(r=>r[0]===id && r[11]==='cad/ga/GA20.step'))",
  "for(const id of ['P077-08','P083-04','P089-46','P083-30'])assert(list.some(r=>r[0]===id && r[11]==='cad/ga/GA20.step'))",
  "for (const [id,file] of [['P254-18','FrontDisc.step'],['P258-06','README.md'],['P258-07','Retainer.step']]) assert(list.some(r=>r[0]===id && r[11]==='cad/discs/'+file))",
  "for(const id of ['P254-16','P258-03','P258-04'])assert.equal(records.find(r=>r[0]===id)[7],'Unmodeled')",
  "for (const [id,file] of [['P228-06','Inner.step'],['P228-10','Outer.step'],['P228-13','README.md']]) assert(list.some(r=>r[0]===id && r[11]==='cad/front-bearings/'+file))",
  "for(const id of ['P228-04','P228-08','P228-12']) assert.equal(records.find(r=>r[0]===id)[7],'Unmodeled')",
  "$('reset').onclick();$('query').value='111941261B';filter();assert(list.some(r=>r[11]==='cad/headlights-closed.step' && r[12].includes('L01R')))",
  "$('reset').onclick();$('query').value='91462411411';filter();assert(list.some(r=>r[12].includes('L12L')))",
  "$('reset').onclick();$('query').value='91463194011';filter();assert(list.some(r=>r[11]==='cad/lighting.step' && r[12].includes('L20R') && r[12].includes('L21R')))",
  "assert(records.find(r=>r[0]==='P358-35')[12].includes('L26R'))",
  "for(const [id,file] of Object.entries({'P301-16':'QuarterL','P301-20':'QuarterR','P320-03':'Deck'})){const r=records.find(r=>r[0]===id);assert(r[7]==='Study' && r[11]==='cad/rear/'+file+'.step')}",
  "for(const id of ['P223-40','P223-43','P226-10','P226-12','P230-03','P231-18','P238-34','P428-02','P254-24','P254-54','P254-58','P256-16','P256-26']){const r=records.find(r=>r[0]===id);assert(r[6]!=='outside' && r[7]==='Study' && r[11]==='cad/axle/FrontAxle.step',id)}",
  "for(const id of ['P223-34','P223-37']) assert.equal(records.find(r=>r[0]===id)[6],'outside')",
  "for(const id of ['P302-23','P302-24','P302-25','P302-26','P302-27','P302-29','P302-30','P302-34','P302-35','P302-37','P302-41','S16']){const r=records.find(r=>r[0]===id);assert(r[7]==='Study' && r[11]==='cad/rockers/Rockers.step', id)}",
  "for(const [file,ids] of Object.entries({Hatch:['P317-03','P317-62','P318-02','P317-45','P365-18'],Bumper:['P304-15','P306-27','P306-28']})){for(const id of ids){const r=records.find(r=>r[0]===id);assert(r[7]==='Study' && r[11]==='cad/tail/'+file+'.step',id)}}",
  "for(const id of ['P305-05','P304-03','P305-36','P305-38','P364-63','P365-08','P304-23']){const r=records.find(r=>r[0]===id);assert(r[7]==='Study' && r[11]==='cad/fenders/Bumper.step')}",
  "for(const [id,key] of [['P180-36','GearCase'],['P176-03','ClutchDisc'],['P242-63','CVStarOutL'],['P242-45','RearHubR'],['P243-14','RearStubL']]){const r=records.find(r=>r[0]===id);assert(r[7]==='Study'&&r[11]==='cad/drive/Drivetrain.step'&&r[12].includes(key))}",
  "for(const [id,key] of [['P283-03','BrakeArm'],['P291-14','C03'],['P354-14','InnerLowerL'],['P329-19','WinderKnobR']]){const r=records.find(r=>r[0]===id);assert(r[7]==='Study'&&r[11]==='cad/controls/Controls.step'&&r[12].includes(key))}",
  "for(const [id,key] of [['P342-15','DoorBoardL'],['P343-24','DoorPullR'],['P359-35','CrashPad'],['P454-22','TachCan'],['P455-14','SpeedCan']]){const r=records.find(r=>r[0]===id);assert(r[7]==='Study'&&r[11]==='cad/cabin/Cabin.step'&&r[12].includes(key))}",
  "for(const [id,key] of [['P297-16','F04'],['P297-05','F05L'],['P297-27','F07R'],['P297-36','U05L'],['P294-49','R02']]){const r=records.find(r=>r[0]===id);assert(r[7]==='Study'&&r[11]==='cad/seams/Seams.step'&&r[12].includes(key))}",
  "for(const [id,key] of [['P301-05','U03'],['P368-38','G38'],['P369-55','PostRailL'],['P369-59','PostRailR']]){const r=records.find(r=>r[0]===id);assert(r[7]==='Study'&&r[11]==='cad/windshield/Windshield.step'&&r[12].includes(key))}",
  "for(const [id,key] of [['P368-57','G39'],['P369-02','E14L'],['P369-06','E14R'],['P369-15','E12L'],['P369-16','E12R']]){const r=records.find(r=>r[0]===id);assert(r[7]==='Study'&&r[11]==='cad/targa/Targa.step'&&r[12].includes(key))}",
  "for (const [id,name] of Object.entries({'P251-02':'Road','P251-12':'Road','P251-29':'Road','P251-31':'Road','P350-23':'Bucket','P351-34':'Bucket','P352-47':'Bucket','P450-03':'Signals'}))assert(records.some(r=>r[0]===id&&r[7]==='Study'&&r[11]==='cad/fitments/'+name+'.step'))",
  "assert(records.find(r=>r[0]==='P444-02')[7]==='Unmodeled')",
  "$('reset').onclick();$('query').value='91454204310';filter();assert(list.some(r=>r[11]==='cad/regulators.step' && r[12].includes('G22L')))",
  "$('reset').onclick();$('query').value='91454204012';filter();assert(list.some(r=>r[11]==='cad/glazing.step' && r[12].includes('G11R') && r[12].includes('G32R')))",
  "for(const id of ['P334-27','P334-30']){const row=records.find(r=>r[0]===id);assert(row[7]==='Study' && row[12].includes('G01'))}",
  "assert(records.find(r=>r[0]==='P335-08')[7]==='Unmodeled')",
  "$('reset').onclick();$('query').value='91450509210';filter();assert(list.some(r=>r[11]==='cad/tail/Bumper.step' && r[12].includes('B05')))",
  "$('reset').onclick();$('query').value='91451202210';filter();assert(list.some(r=>r[11]==='cad/tail/Hatch.step' && r[12].includes('B13')))",
  "$('reset').onclick();$('query').value='91455926710';filter();assert(list.some(r=>r[12].includes('B12L') && r[12].includes('B12R')))",
  "$('reset').onclick();$('query').value='91453116710';filter();assert.equal(list[0][11],'cad/exterior.step');assert(list[0][12].includes('E04L'))",
  "$('reset').onclick();$('query').value='91456390111';filter();assert.equal(list[0][11],'cad/targa/Targa.step')",
  "$('reset').onclick();$('query').value='91450390411';filter();assert.equal(list[0][11],'cad/rear/QuarterR.step');assert(list[0][12].includes('E02R') && list[0][12].includes('U12R'))",
  "$('reset').onclick();$('scope').value='supplement';filter();assert(list.some(r=>r[0]==='S25' && r[11]==='cad/fenders/FenderL.step' && r[12].includes('E01L')));assert(list.some(r=>r[0]==='S26' && r[11]==='cad/fenders/FenderR.step'))",
  "$('reset').onclick();$('query').value='91450305710';filter();assert.equal(list[0][11],'cad/windshield/Windshield.step');assert(list[0][12].includes('U01'))",
  "$('reset').onclick();$('query').value='91450194411';filter();assert.equal(list[0][11],'cad/chassis.step');assert(list[0][12].includes('U14R') && list[0][12].includes('R14R'))",
  "$('reset').onclick();$('query').value='91450103310';filter();assert.equal(list.length,1);assert.equal(list[0][11],'cad/seams/Seams.step');assert(list[0][12].includes('F06L'))",
  "$('reset').onclick();$('query').value='91450701510';filter();assert.equal(list[0][11],'cad/seams/Seams.step');assert(list[0][12].includes('R02'))",
  "$('reset').onclick();$('query').value='91450143510';filter();assert.equal(list[0][11],'cad/chassis.step');assert(list[0][12].includes('R06L'))",
  "$('reset').onclick();$('scope').value='EC';filter();assert(list.some(r=>r[6]==='EC'));assert(!list.some(r=>r[6]==='GA'))",
  "$('reset').onclick();$('scope').value='GA';filter();assert(list.some(r=>r[6]==='GA'));assert(!list.some(r=>r[6]==='EC'))",
  "$('reset').onclick();$('sys').value='0';filter();assert(list.length && list.every(r=>r[1][0]==='0'))",
  "$('reset').onclick();$('scope').value='supplement';filter();assert(list.length>=23);$('status').value='Study';filter();assert(list.some(r=>r[0]==='S04' && r[12].includes('C17RO') && r[11]==='cad/center.step'))",
  "$('reset').onclick();$('query').value='91451226311';filter();assert.equal(list[0][7],'CAD on file')",
  "$('query').value='no-such-part';filter();assert.equal(list.length,0)",
  "$('reset').onclick();$('scope').value='all';filter();assert.equal(list.length,records.length)"
].join(';\n'),ctx);
console.log('Tracker passed search, status, EC/GA, links, system, pagination, supplement and reset tests.');
