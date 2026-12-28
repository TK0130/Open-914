"""Write a local WebGL smoke test using the actual viewer HTML and model."""
from pathlib import Path

root = Path(__file__).resolve().parents[2]
page = (root / "viewer/index.html").read_text(encoding="utf-8-sig")
test = """<script>
(async()=>{
 const check=(x,m)=>{if(!x)throw Error(m)};
 const wait=async()=>{while(!ready)await new Promise(r=>setTimeout(r,50))};await wait();
 check(active.length===1782,'active');
 check(active.some(o=>o.key==='DashStrip'&&o.number==='914 552 263 10')&&!active.some(o=>o.group===railGroup),'installed trim, bench rails');
 check(active.filter(lateSupport).length===72&&active.some(o=>o.key==='HungCover')&&!active.some(o=>supportSet.omitted.includes(o.key)||['TailCase','GACaseL','GACaseR'].includes(o.key)),'no old supports');
 check(active.every(o=>!cabinPose[o.key]||o.shift[0]===cabinPose[o.key][0]),'service cabin placement');
 check($('native').href.endsWith('/InductionDrive.FCStd')&&$('step').href.endsWith('/Open914-complete.step')&&active.filter(flowPart).length===16&&!active.some(o=>oldFlow.has(o.key)),'installed heater');
 check(active.find(o=>o.key==='SupportBar').number==='914 375 161 05'&&active.find(o=>o.key==='SupportHousingR').number==='914 375 025 00','mount numbers');
 check(active.filter(djetInstalled).length===107&&!active.some(o=>earlierGas.has(o.key)||o.key==='InPlenum'),'installed GA intake');
 const restPose=new Map(active.map(o=>[o.key,o.shift.slice()]));
 const shifted=o=>o.shift.some((x,i)=>Math.abs(x-restPose.get(o.key)[i])>.00001);
 check(active.filter(rearService).length===41&&!active.some(o=>retired.has(o.key)),'rear service registration');
 check(!scope.hidden&&scope.options[0].text==='Entire vehicle','whole car scope');
 scope.value='Part groups/Rear fuel pump';$('range').value=67;$('range').oninput();
 check(active.filter(shifted).length===12&&active.filter(shifted).every(o=>o.group==='Rear fuel pump'),'local pump explosion');
 scope.value='Assemblies/GA exhaust';scope.onchange();
 check(active.filter(shifted).length===61&&active.filter(shifted).every(o=>newExhaust(o)||o.key.startsWith('FlowPlate')),'exhaust scope');
 check(active.filter(tunnelFuel).length===3&&active.some(o=>o.key==='RouteTunnel')&&active.filter(exhaustParts).length===28&&active.filter(fitting).length===21&&!active.some(o=>earlierRear.has(o.key)),'exhaust and filter installed');
 scope.value='Assemblies/Engine supports';scope.onchange();
 check(active.some(shifted)&&active.filter(shifted).every(engineSupport),'switch assembly');
 scope.value='';scope.onchange();check(active.filter(shifted).length>900,'global explode');
 $('assemble').click();check(!active.some(shifted)&&+$('range').value===0,'reassemble');
 check(partReference(catalog.find(o=>o.key==='E01L')).includes('unconfirmed'),'no invented number');
 check(partReference(catalog.find(o=>o.key==='SeatHeadL')).includes('assembly P/N'),'assembly number');
 const xy=canvas.getBoundingClientRect(),pt={clientX:xy.left+xy.width*.5,clientY:xy.top+xy.height*.5};
 const hit=draw(pt);check(hit,'pick');const list=$('list');list.scrollTop=854;
 const top=list.scrollTop,pageTop=window.scrollY;
 drag=[pt.clientX,pt.clientY,0,false];canvas.onpointerup(pt);await wait();
 const detail=inspect.state;
 async function detailReady(n){
  for(let i=0;i<150&&detail.active.length!==n;i++)await new Promise(r=>setTimeout(r,50));
  check(detail.active.length===n&&!$('detailMessage').textContent&&detail.gl.getError()===0,'detail '+n+' '+$('detailMessage').textContent);
 }
 await detailReady(1);
 check(pick===hit&&detail.active[0].key===hit.key&&list.scrollTop===top&&top>0&&window.scrollY===pageTop,'pick without scrolling');
 const mainZoom=zoom;$('detailIn').click();check(detail.zoom>1&&zoom===mainZoom,'independent zoom');
 $('detailSource').value='view/muffler';$('detailSource').onchange();await detailReady(30);
 $('detailRange').value=275;$('detailRange').oninput();
 check(detail.active.some(o=>o.shift.some(Boolean))&&+$('range').value===0&&pick===hit,'assembly explosion');
 await selectPart(hit);await detailReady(1);
 $('hide').click();await wait();check(active.length===1781,'hide');
 $('restore').click();await wait();check(active.length===1782,'restore');
 for(const [tray,[group]] of Object.entries(petTrays)){
  const key='pet'+tray.toLowerCase();
  G.value=key;change();await wait();
  check(active.length>0&&active.every(o=>!o.base&&o.group===group&&viewFor(o)===key&&partReference(o).includes(o.number)),key+' loose parts');
  check($('native').href.endsWith('/'+tray+'.FCStd')&&$('step').href.endsWith('/'+tray+'.step')&&$('guide').href.includes('catalog/index.md#'),key+' downloads');
  if(['CarrierBearings','GeneratorBearings','RadialSeals','OilControl','RingPack','MainSets','RearBearing'].includes(tray)){
    check(active.length===({RadialSeals:10,OilControl:5,RingPack:1,MainSets:4,RearBearing:1}[tray]||2)&&active.every(o=>o.bearingFaces.reduce((a,b)=>a+b)===o.faces),tray+' material ranges');
    await selectPart(active[0]);await detailReady(1);
    check(!$('detailRange').disabled&&detail.active[0].key===active[0].key,tray+' single assembly explosion');
    $('detailRange').value=200;$('detailRange').oninput();
    check(+$('range').value===0&&detail.gl.getError()===0,tray+' independent explosion');
    $('range').value=190;draw();
    check(gl.getError()===0,tray+' exploded');
  }
  if(tray==='SignalLamps'){
    check(active.length===7&&active.every(o=>o.lampFaces.reduce((a,b)=>a+b)===o.faces),'lamp material ranges');
    const dual=active.find(o=>o.key==='PET90063112890');
    await selectPart(dual);await detailReady(1);
    check(detail.active[0].key===dual.key&&detail.active[0].lampFaces[3]>0,'lamp glass in detail view');
  }
  check(gl.getError()===0,key+' WebGL');
 }
 for(const [key,n] of Object.entries({engine:365,powertrain:575,oil:71,cooler:24,arms:27,armleft:27,armbox:9,armpivot:6,armend:2,armbracket:2,armfit:10,armrail:4,koni:30,konifront:12,konirear:18,brakecircuit:98,proportioning:14,banjo:7,frontlines:36,rearlines:42,tunnelpipe:20,fronthose:10,frontbrakehoser:10,rearhose:10,rearbrakehoser:10,brakeunion:3,hoseend:4,brakesupply:41,brakemaster:16,warningcontact:6,pushrod:5,brakejar:19,fillerbasket:3,jarstrap:7,brakefeed:6,inletseats:6,handrelease:13,ratchet:3,pushbutton:4,parkcables:36,parkyoke:11,parkfork:5,parkboots:8,brakefit:68,brakeleft:68,brakemodule:67,fittedcar:1990,parkbrake:12,adjusters:18,bleeders:4,newcal:57,shields:9,steelrear:1,rearcaliper:23,calleft:23,calbody:4,calpiston:4,calbore:5,caldisc:25,calrim:26,rearbrakes:11,padface:2,padleft:11,padpins:7,padcompare:2,padright:13,paddisc:13,brakecar:1882,rearcar:1860,rearmodule:94,outerstack:10,outerleft:10,outerbolt:2,pumpclear:10,axlepivots:26,axlepivotleft:26,axleinner:4,axleouter:3,pivotthreads:4,mountcheck:21,mountleft:21,mountprofile:4,mountpad:4,mountboss:5,mountpair:8,rearhardware:18,liftpair:71,lamptravel:34,pivotinner:11,pivotouter:9,liftpod:5,powerfix:73,enginebar:41,gearfix:32,gearinsert:3,barsolo:1,supportdrive:817,servicedrive:861,exhaustdrive:927,gaexhaust:54,hangerdrive:973,gahanger:32,coverposts:8,newexhaust:61,jointpair:29,rearplumbing:54,pumpmount:24,pumpclips:10,clipdetail:3,connections:946,blower:11,fuelplumbing:34,hanger:5,hangerfit:15,shifttravel:16,shiftoriginal:16,exhaustfit:63,leftheat:13,rightheat:13,primaries:18,muffler:30,fuelrear:24,filteronly:3,servicelayout:47,shiftrod:15,rearflow:16,pumpfit:17,flappers:10,heating:17,baseline:1389,sweep:49,bladeparts:12,distribution:27,drainfit:8,washroute:12,tankloops:9,fuelrun:13,circuits:71,cowlbay:91,airintake:13,airfan:4,wipers:19,wiperfit:33,wiperparts:19,washer:5,pipes:7,fuelfit:8,fuelbay:51,fueltank:43,fuelmount:11,filler:22,fuelsender:12,fuelcheck:48,fuelshaft:10,sparefit:29,spareclamp:5,towfit:3,stowfloor:8,stowcompare:4,frontbay:45,baycable:9,baypan:13,lampwell:5,baybrace:5,lampfit:21,crosspanel:30,nosebare:1,nosecheck:26,noseplug:1,lockseat:19,hoodtrace:35,tracehinge:5,lowerlock:9,lockpair:21,pullroute:17,hoodsprings:12,springend:6,hoodopen:35,gutter:22,gutterfit:42,hood:20,hoodframe:1,hoodhinge:3,hoodlatch:12,hoodbed:35,drains:6,drainpipe:1,lidseal:8,trough:7,sealprofile:2,divider:2,boge:16,damper:8,damperfoot:3,damperhead:4,sway:25,swaybar:1,swaylinks:3,swayjoint:3,swaysocket:1,swaymount:8,swayplates:2,swaystrap:2,shockpin:4,pinball:1,shocknut:2,pivotlocks:10,pivotnut:2,wheelends:10,endright:10,endbolt:2,endplate:1,endstack:48,enddisc:49,shimkit:21,camshims:3,cambolt:2,camplug:1,corrected:286,doorstations:8,revisedwheel:10,newrail:3,consolefit:3,archfit:6,wheelcheck:7,railcheck:3,strut:12,struthead:10,strutseat:3,strutbearing:11,tubfit:813,tubcar:1511,tubpan:56,tubseat:37,tubports:11,tubsides:22,tubparts:11,mounted:705,datums:43,mountcompare:42,casepads:8,datumbody:73,datumwall:9,transmount:32,transend:15,transcore:3,fork:1,tailfit:31,tailfloor:38,carrier:37,isolators:14,outermount:11,bar:1,lowerwall:1,mountfit:597,wallfit:98,cooling:56,airfit:421,airspace:60,fan:17,housing:19,flaps:18,thermostat:9,tin:2,oilfit:73,oilpump:32,pumppair:3,oilfilter:11,strainer:10,sender:10,pressure:8,timing:182,camshaft:14,camgears:7,pushrods:40,follower:5,rockerarms:36,rockerfit:65,valves:29,intake:7,exhaust:7,locks:4,chambers:5,crank:50,gacase:2,gahead:1,gabank:58,piston:10,flywheel:17,drivetrain:210,transaxle:27,diff:21,clutch:9,shaft:51,cvjoint:24,cvcore:8,rearhub:38,rearfit:45,rearbearing:33,frontaxle:229,suspension:41,spindle:56,caliper:24,discfit:32,splash:7,pivots:6,steering:42,rack:19,column:23,handwheel:12,universal:3,columnfit:28,rockers:2,leftsill:36,rightsill:36,jackpoint:3,sillend:4,sillbase:3,sillpin:2,hatch:24,hatchunder:15,rain:3,rearbumper:6,bumperback:6,cowl:2,cowlfit:15,windshield:8,glassfit:19,surround:15,post:25,signal:1,wheel:80,driver:11,shell:1,padding:6,trimseat:5,running:180,interior:559,dashglass:82,dashback:71,dashstrip:1,fuelrails:4,injection:40,injector:7,injectors:28,fuelreg:8,branches:10,guideleft:5,guideright:5,branchfit:19,heaterflow:16,flowfit:22,breathing:109,heatcut:4,heatjoint:2,heatpair:24,heaterduct:6,thermalfit:258,bailleft:21,bailright:21,tubehxiar:10,tubehxear:10,tubehxibr:10,tubehxebr:10,tubehxial:10,tubehxeal:10,tubehxibl:10,tubehxebl:10,pivotflex:4,pivotheat:20,pivotfit:224,accessfit:60,accessiar:8,accessear:8,accessibr:8,accessebr:8,accessial:8,accesseal:8,accessibl:8,accessebl:8,clipwire:19,cliphead:107,clipfit:224,clipcover:4,clipbail:4,clippull:5,clipsection:5,railhead:106,railfit:220,railbox:3,railcycle:36,railarm:1,railpull:5,linkcycle:36,linkhead:106,linkfit:220,linkarms:36,linkpull:5,slopefit:184,slopehead:71,slopecycle:23,slopegear:56,slopecase:34,slopepull:13,gridfit:124,gridcore:2,griddeck:20,gridfix:48,gridmount:47,gridlimit:15,gridpull:25,portcar:1918,portfit:582,porthead:5,portguides:4,portpull:25,shaftbench:36,shaftclash:15,boxcar:1918,boxfit:582,boxstroke:10,boxpress:6,boxseat:4,boxarms:8,valvecycle:200,valveone:26,camphase:16,covertravel:9,bankservice:582,revisedtin:19,bankheater:23,bankvalves:181,bankrod:9,bankwires:84,bankfuel:94,bankfit:223,banklayout:9,bankcrank:46,bankinlet:59,bankout:28,bankbarrel:1,breatherfit:192,oilpath:27,towercase:18,freshplenum:1,revisedair:10,plugreview:132,sparkplug:6,plugbank:11,plugtin:4,oilfiller:17,fillerfit:22,pcv:5,canister:6,flashback:3,vaporlines:15,sparkfit:108,ignition:58,distributor:23,igncoil:10,plugleads:25,vacuum:62,mps:20,decel:11,loopfit:82,fuelloop:14,fuelpath:50,idleair:18,linkage:16,airbox:11,coldstart:5,induction:21,throttle:9,retainer:24,intakefit:60,dashboard:71,instruments:28,dashpanel:42,doorleft:14,doorright:13,cockpit:110,lower:91,pedals:18,boards:19,shifter:14,tunnel:23,handbrake:8,runners:39,release:4,grab:2,winder:4,allbrakes:152,targa:9,roofunder:9,roofline:56,trunk:41,quarters:2,deck:2,nose:55,bumper:7,corner:55,wings:2,body:371,front:42,rear:3,frontpan:16,rearpan:7,footwell:8,sillshell:9,structure:118,inner:24,outer:17,skins:16,seat:1,foam:1,roller:1,seal40:3,seal38:3,rearalt:1})){
 G.value=key;change();await wait();check(active.length===n,key+active.length);
 if(key==='koni')check(active.every(o=>o.category==='image reference CAD'&&o.number===(o.key.startsWith('KDF')?'PCG 341 903 50':'PCG 333 051 50')),'damper numbers');
 if(key==='brakecircuit')check(active.every(o=>o.category==='image reference CAD')&&active.find(o=>o.key==='HPRegValve').number==='914 355 065 01'&&$('step').href.endsWith('/BrakeCircuit.step')&&$('guide').href.endsWith('#brake-circuit'),'late lines');
 if(key==='brakesupply')check(active.every(o=>o.category==='image reference CAD')&&active.find(o=>o.key==='HMHousing').number==='914 355 012 00'&&$('step').href.endsWith('/BrakeHydraulics.step')&&$('guide').href.endsWith('#brake-hydraulics'),'hydraulics');
 if(key==='handrelease')check(active.filter(releasePart).length===6&&!active.some(o=>o.key==='ParkRod')&&$('native').href.endsWith('/HandRelease.FCStd'),'hand lever release');
 if(key==='parkcables')check(active.every(o=>o.category==='image reference CAD')&&$('native').href.endsWith('/ParkingCables.FCStd')&&$('step').href.endsWith('/ParkingCables.step'),'parking linkage');
 if(key==='brakefit')check(active.find(o=>o.key==='BWCenterR').number==='914 361 016 00'&&$('native').href.endsWith('/BrakeCorner.FCStd')&&$('step').href.endsWith('/BrakeControls.step')&&$('guide').href.endsWith('#rear-brake-installation'),'brake fit links');
 if(key==='fittedcar')check(active.filter(completeEnd).length===136&&!active.some(o=>/^(SportR|WESeat|RCBodyIn)[LR]$/.test(o.key)),'rear brake alternatives');
 if(key==='shields')check($('step').href.endsWith('/BrakeShields.step')&&active.find(o=>o.key==='BSPlateR').number==='914 352 801 00','rear shield links');
 if(key==='rearcaliper')check(active.find(o=>o.key==='RCBodyOutR').number==='914 352 424 00'&&$('native').href.endsWith('/RearCalipers.FCStd')&&$('step').href.endsWith('/RearCalipers.step')&&$('guide').href.endsWith('#rear-caliper-trial'),'caliper links and number');
 if(key==='calleft')check(active.find(o=>o.key==='RCBodyInL').number==='914 352 423 00','left caliper number');
 if(key==='calrim')check(active.filter(caliper).length===12&&active.some(o=>o.key==='SportRR'),'caliper wheel comparison');
 if(key==='rearbrakes')check(active.find(o=>o.key==='RBHeavyR').number==='914 352 925 00'&&$('native').href.endsWith('/RearBrakes.FCStd')&&$('step').href.endsWith('/RearBrakes.step')&&$('guide').href.endsWith('#rear-brake-hardware'),'rear brake links and number');
 if(key==='brakecar')check(active.filter(rearBrake).length===22&&!active.some(o=>o.key==='RBEqual')&&active.filter(rearModule).length===94,'brake context');
 if(key==='dashglass')check(active.some(o=>o.key==='G01')&&active.some(o=>o.key==='CrashPad')&&$('native').href.endsWith('/DashFit.FCStd'),'screen and hood');
 if(key==='dashstrip')check($('step').href.endsWith('/DashSeal.step'),'trim download');
 if(key==='injector')check(active.find(o=>o.key==='JetCanLF').number==='039 906 031'&&$('step').href.endsWith('/Injection.step'),'GA injector');
 if(key==='breathing'||key==='loopfit'||key==='fuelpath'){
  check(active.find(o=>o.key==='DRegCup').shift[0]===fuelPose.regulator[9]&&active.find(o=>o.key==='JetCanLF').shift[0]===jetPose.LF[9],'fuel registration');
  check(!active.some(o=>earlierGas.has(o.key)),'old fuel routes');
 }
 if(key==='breathing')check(active.some(o=>o.key==='AuxGADistributor')&&!active.some(o=>o.key==='InPlenum')&&$('native').href.endsWith('/BreathingFit.FCStd'),'revised plenum');
 if(key==='airbox')check(active.find(o=>o.key==='BoxPaper').number==='039 129 620 A'&&$('step').href.endsWith('/AirBox.step'),'filter');
 if(key==='thermalfit'){
  check(active.some(o=>o.key==='GABenchShaftAL'&&o.shift[2]===-35)&&!active.some(o=>o.key.startsWith('GAPivotHead')),'oval receiver registration');
  check(thermalFixed.every(k=>active.some(o=>o.key===k))&&$('native').href.endsWith('/ThermalFit.FCStd'),'heater fixtures');
 }
 if(key==='heatcut')check(active.some(o=>o.number==='039 256 251')&&$('step').href.endsWith('/PortSection.step'),'copper seat');
 if(key==='heatpair')check(active.filter(o=>o.key.startsWith('GAThermElbow')&&o.number==='022 256 121').length===2&&$('step').href.endsWith('/HeatShell.step'),'elbow links');
 if(heatHand()){
  $('range').value=7;draw();
  const bail=active.find(o=>o.key==='GAPivotBail'+heatHand());
  check((heatHand()==='R'?-1:1)*bail.joint[1]>.39&&flexShapes()[10.5].vao&&gl.getError()===0,'wire flex '+key);
  $('range').value=heatHand()==='R'?16:8;draw();
  check($('trialReadout').textContent.includes('Heater contact'),'release contact '+key);
 }
 if(hxMoves()){
  const poseIndex=hxMoves().findIndex(p=>p.hits.length);
  check(poseIndex>0&&hxMoves()[0].hits.length===0,'withdrawal conflict '+key);
  $('range').value=poseIndex;draw();
  const tube=active.find(o=>o.key==='GASlopeTube'+hxTag());
  check(tube.shift[1]===hxMoves()[poseIndex].shift[1]&&$('trialReadout').textContent.toLowerCase().includes('contact'),'revised route '+key);
 }
 if(key==='pivotfit')check(active.some(o=>o.key==='GABenchShaftAL'&&o.shift[2]===-35)&&!active.some(o=>/^GA(RailHead|ClipBail)/.test(o.key)),'new pivots');
 if(key==='pivotheat'||key==='pivotflex'){
  check($('range').max==='19'&&$('native').href.endsWith('/PivotFit.FCStd'),'pivot motion controls');
  $('range').value=7;draw();
  check(Object.values(pivotMeshes).every(o=>o.vao)&&$('trialReadout').textContent.includes('10.5 mm')&&gl.getError()===0,'flex meshes');
  $('range').value=0;draw();
  check($('trialReadout').textContent.includes(key==='pivotheat'?'Heater contact':'Seated'),'heater interference');
 }
 if(accessIds.includes(key)){
  const tag=accessKey(),tube=active.find(o=>o.key==='GASlopeTube'+tag);
  check(tube&&$('range').max==='10'&&$('native').href.endsWith('/TubeAccess.FCStd'),'tube view '+tag);
  $('range').value=6;draw();
  check(tube.shift[1]===accessTrials[tag][6].shift[1]&&$('trialReadout').textContent.includes('Contact'),'tube witness '+tag);
  check(active.filter(o=>o.key.startsWith('HXEar')).every(o=>o.shift[0]===bankOffsets[o.key]),'registered flanges '+tag);
 }
 if(clipViews.includes(key)){
  const part=k=>active.find(o=>o.key===k);
  if(['cliphead','clipwire','clipfit'].includes(key)){
   check(part('GAClipSpringL').number==='021 109 339'&&part('GAClipBlockA1L').shift.every(v=>v===0)&&!part('GABenchBlockA1L'),'retainer and support registration');
   check(part('GABenchShaftAL').shift[2]===-35&&$('native').href.endsWith('/ClipFit.FCStd')&&$('step').href.endsWith('/ClipSet.step'),'retainer links and shaft');
   if(key!=='clipfit'){
    document.querySelector('[data-angle="465"]').click();
    check(part('GARailArmIAL').joint[1]<-.27&&part('GASlopePushIAL').joint[1]>0&&part('GAClipSpringL').joint[1]===0,'stationary wire');
   }
  }
  if(key==='clipcover'){
   $('range').value=100;draw();
   check(part('GAClipBailL').shift[1]<part('GARailCoverL').shift[1]&&part('GARailHeadL').shift[1]===0,'cover wire order');
  }
  if(key==='clipbail'){
   $('range').value=3;draw();
   check($('range').max==='8'&&$('trialReadout').textContent.includes('Rigid contact')&&Math.abs(part('GAClipBailL').joint[1]-Math.sin(8*pi/180))<1.e-6,'bail rotation');
  }
  if(clipAccess()){
   check($('range').max==='72'&&$('explodeScope').hidden,'bench travel');
   for(const i of [0,32,48,72]){
    $('range').value=i;draw();
    const q=part('GASlopeTubeIAR'),seal=part('GASlopeSealOuterIAR');
    check(q.joint[1]===clipPath[i].joint[1]&&seal.shift.every((v,j)=>v===q.shift[j])&&q.shift[1]===clipPath[i].shift[1],'bench positions');
    check(part(key==='clipsection'?'GASectionHeadIAR':'GARailHeadR').shift.every(v=>v===0),'fixed receivers');
   }
   check($('trialReadout').textContent.includes('245 mm'),'full pull');
  }
 }
 if(railViews.includes(key)){
  const part=k=>active.find(o=>o.key===k);
  if(key==='railhead'||key==='railfit'){
   check(part('GARailHeadL')&&part('GARailCorkL')&&part('GARailArmEBL')&&!part('GALinkArmEBL')&&!part('GAFormCoverL')&&!part('GASlopeHeadL'),'revised housing');
   check(part('GABenchShaftAL').shift[2]===-35&&part('GARailCorkL').shift.every(x=>x===0),'housing datums');
   check($('native').href.endsWith('/RailFit.FCStd')&&$('step').href.endsWith('/RailBox.step'),'rail downloads');
   if(key==='railhead')check(+$('crankAngle').value===70.5&&part('GARailArmEBL').joint[1]<-.25&&!hitsCover(part('GARailArmEBL')),'outer exhaust peak');
  }
  if(key==='railbox'){
   $('range').value=100;draw();
   check(!part('GARailHeadL').shift.some(Boolean)&&part('GARailCorkL').shift[1]===-115&&part('GARailCoverL').shift[1]===-196,'ordered seal explosion');
   $('range').value=0;draw();
  }
  if(key==='railcycle'){
   document.querySelector('[data-angle="465"]').click();
   check(part('GARailArmIAL').joint[1]===part('GALinkScrewIAL').joint[1]&&part('GASlopeSpringIAL').compression< -10&&!part('GALinkArmIAL'),'revised rocker motion');
  }
  if(key==='railpull'){
   for(const [i,msg] of [[2,'Clear'],[3,'Contact'],[7,'Clear']]){
    $('range').value=i;draw();
    check($('trialReadout').textContent.includes(msg)&&part('GASlopeTubeIAR').joint[1]===railPull[i].joint[1],'revised tube study');
   }
  }
 }
 if(key.startsWith('link')&&linkViews.includes(key)){
  const part=k=>active.find(o=>o.key===k);
  if(key==='linkfit'||key==='linkhead'){
   check(part('GASlopeHeadL')&&part('GABenchShaftAL').shift[2]===-35&&part('GAFormCorkL').shift[2]===-30,'rocker registration');
   check($('native').href.endsWith('/LinkFit.FCStd')&&$('step').href.endsWith('/LinkGear.step'),'rocker files');
  }
  if(key==='linkcycle'||key==='linkhead'){
   document.querySelector('[data-angle="465"]').click();
   const arm=part('GALinkArmIAL'),rod=part('GASlopePushIAL'),valve=part('GASlopeValveIAL');
   check(arm.joint[1]<-.27&&arm.joint[1]===part('GALinkScrewIAL').joint[1]&&hitsCover(arm),'moving rocker contact');
   check(rod.joint[1]>0&&valve.joint[2]>9.81&&valve.joint[3]>2.1&&part('GASlopeSpringIAL').compression< -10,'linked motion');
   check($('liftReadout').textContent.includes('10.08 mm')&&!$('liftReadout').textContent.includes('piston'),'linked readout');
   if(key==='linkcycle')check(part('GATappetIAL').joint[2]< -7&&!part('GASlopeTubeIAL'),'tappet travel');
   $('crankAngle').value=720;updateCycle();draw();
   check(!hitsCover(arm)&&arm.joint[1]===0&&valve.joint[2]===0,'return to base circle');
  }
  if(key==='linkpull'){
   check($('range').max==='8'&&$('explodeScope').hidden,'tilt inspection');
   for(const [i,contact] of [[0,false],[5,true],[8,false]]){
    $('range').value=i;draw();
    const tube=part('GASlopeTubeIAR'),ring=part('GASlopeSealOuterIAR');
    check(Math.abs(Math.hypot(...tube.shift)-linkPull[i].mm)<1e-6&&tube.joint[1]===ring.joint[1]&&Math.abs(tube.joint[1]-Math.sin(linkPull[i].deg*pi/180))<1e-7,'tube transform');
    check($('trialReadout').textContent.includes('Contact')===contact,'tilted contact');
   }
  }
 }
 if(key==='slopefit'||key==='slopehead'){
  const part=k=>active.find(o=>o.key===k);
  check(part('GASlopeHeadL')&&part('GABenchStudA1L').shift[2]===-35&&part('GAGridStud1L').shift.every(v=>v===0)&&!part('GAGridHeadL'),'inclined bank');
  check($('native').href.endsWith('/InclinedFit.FCStd')&&$('step').href.endsWith('/InclinedHeads.step'),'inclined links');
  if(key==='slopefit')check(part('GAFormCorkL').shift[2]===-30&&part('GASlopeTubeIAR')&&!part('GAPathTubeIAR'),'tube datums');
 }
 if(key==='slopecycle'){
  const part=k=>active.find(o=>o.key===k);
  document.querySelector('[data-angle="465"]').click();
  const [c,s,dy,dz]=part('GASlopeValveIAL').joint;
  check(dy>9.5&&dz>2&&Math.abs(Math.atan2(dz,dy)-12.5*Math.PI/180)<1e-6,'inclined travel');
  check(part('GASlopeSpringIAL').compression< -9.82&&part('GASlopePortGuideIAL').joint[2]===0&&part('GABenchShaftAL').shift[2]===-35,'spring and shaft registration');
  check(!$('liftReadout').textContent.includes('piston')&&gl.getError()===gl.NO_ERROR,'valve readout');
 }
 if(key==='slopepull'){
  check($('range').max==='2'&&$('explodeScope').hidden,'inclined pull');
  for(let i=0;i<3;i++){
   $('range').value=i;draw();
   const tube=active.find(o=>o.key==='GASlopeTubeEBR'),ring=active.find(o=>o.key==='GASlopeSealOuterEBR');
   const mm=i?slopeData.pull.EBR[i===1?'Tube':'SealOuter'].pull_mm:0;
   check(Math.abs(Math.hypot(...tube.shift)-mm)<1e-6&&tube.shift.every((v,j)=>v===ring.shift[j]),'inclined tube positions');
  }
 }
 if(key==='gridfit'||key==='gridmount'){
  const part=k=>active.find(o=>o.key===k);
  check(part('GAGridHeadR')&&part('GABenchStudA1R').shift[2]===9&&part('GAGridStud1R').shift.every(v=>v===0)&&!part('GAPortHeadR'),'grid assembly registration');
  check($('native').href.endsWith('/GridFit.FCStd')&&$('step').href.endsWith('/GridHeads.step'),'grid links');
 }
 if(key==='gridlimit'){
  check(active.find(o=>o.key==='GABenchShaftBR').shift[2]===9&&active.find(o=>o.key==='GAValveIBR').shift[0]===45,'trial and current gear');
 }
 if(key==='gridpull'){
  check($('range').max==='15'&&$('explodeScope').hidden,'grid travel');
  for(const [i,mm] of gridStops.entries()){
   $('range').value=i;draw();
   const tube=active.find(o=>o.key==='GAPathTubeEBR'),ring=active.find(o=>o.key==='GAPathSealOuterEBR');
   check(Math.abs(Math.hypot(...tube.shift)-mm)<1e-6&&tube.shift.every((v,j)=>v===ring.shift[j]),'revised tube position');
   check($('trialReadout').textContent.includes('Metal tube')===(mm>=15&&mm<=35),'revised tube contact');
   check($('trialReadout').textContent.includes('Outer seal')===(mm>=20&&mm<=35),'revised seal contact');
  }
 }
 if(key==='portcar'||key==='portfit'){
  const part=k=>active.find(o=>o.key===k);
  check(part('GAPortHeadR')&&part('GAPortGuideIAL')&&!part('GAGuideIAL')&&!part('GAFormHeadR')&&part('GARockerStudA1R')&&!part('GABenchStudA1R'),'head trial selection');
  check($('native').href.endsWith('/PortFit.FCStd')&&$('step').href.endsWith('/PortHeads.step')&&part('GAValveIAL').shift[0]===-45,'head registration');
  if(key==='portfit'){
   document.querySelector('[data-angle="465"]').click();
   check(part('GAFormLeverIAL').joint[1]<-.27&&part('GAValveIAL').joint[2]>9.82&&part('GAPortGuideIAL').joint[2]===0,'guide and valve travel');
  }else check(part('GAPumpDrive').joint[1]===-1&&Math.abs(part('GACycleCam').joint[1]+1)<1e-6,'parked head study');
 }
 if(key==='portpull'){
  check($('range').max==='2'&&$('explodeScope').hidden,'tube positions');
  for(let i=0;i<3;i++){
   $('range').value=i;draw();
   const tube=active.find(o=>o.key==='GAPathTubeEBR'),ring=active.find(o=>o.key==='GAPathSealOuterEBR');
   check(Math.abs(Math.hypot(...tube.shift)-[0,65,75][i])<1e-6&&tube.shift.every((v,j)=>v===ring.shift[j]),'tube motion');
  }
 }
 if(key==='shaftclash')check(active.some(o=>o.key==='GANut1R')&&active.some(o=>o.key==='GABenchStudA2R')&&$('step').href.endsWith('/ShaftBench.step'),'shaft trial');
 if(key==='boxcar'){
  const part=k=>active.find(o=>o.key===k);
  check($('native').href.endsWith('/BoxDrive.FCStd')&&part('GAFormStatWire')&&part('GAFormHeadL')&&part('GAFormLeverIAR')&&!part('GAStatWire')&&!part('GAPathLeverIAR')&&!part('GACoverL')&&!part('GACam')&&!part('RegCaseL'),'revised car contents');
  check(part('GAPumpDrive').joint[1]===-1&&part('GAPumpIdler').joint[1]===1&&Math.abs(part('GACycleCam').joint[1]+1)<1e-6,'pump phase');
  check(part('GAPistonLA').shift[0]===-44.75&&part('GAValveIAL').shift[0]===-45,'revised car bank registration');
 }
 if(key==='boxfit'){
  check($('native').href.endsWith('/BoxFit.FCStd')&&!$('angleControl').hidden&&$('crankAngle').max==='720','rocker box cycle');
  for(const o of active)check(cyclePose(o,0).every((x,i)=>Math.abs(x-cyclePose(o,720)[i])<.000001),'rocker box return '+o.key);
 }
 if(key==='boxstroke')check(active.find(o=>o.key==='GAFormLeverIAL').joint[1]<-.27&&active.every(o=>!hitsCover(o)),'revised rocker peak');
 if(key==='valvecycle'){
  const part=k=>active.find(o=>o.key===k);
  check(!$('angleControl').hidden&&$('crankAngle').max==='720'&&$('native').href.endsWith('/ValveCycle.FCStd')&&$('step').href.endsWith('/CycleCam.step'),'cycle controls');
  check(part('GACycleCam')&&!part('GACam')&&Math.abs(part('GACycleCam').joint[0]+1)<1e-6,'cam phase at overlap');
  document.querySelector('[data-angle="465"]').click();
  check(part('GAValveIAL').joint[2]>9.82&&part('GASpringIAL').compression>9.82&&part('GAPathLeverIAL').joint[1]<-.27,'intake motion');
  check(part('GAPistonLA').shift[0]===-44.75&&part('GAValveIAL').shift[0]===-45,'cycle bank registration');
  for(const o of active)check(cyclePose(o,0).every((x,i)=>Math.abs(x-cyclePose(o,720)[i])<.000001),'cycle return '+o.key);
 }
 if(key==='valveone'){
  document.querySelector('[data-angle="368"]').click();check($('liftReadout').textContent.includes('6.49 mm to piston'),'intake approach');
  document.querySelector('[data-angle="353"]').click();check($('liftReadout').textContent.includes('7.41 mm to piston'),'exhaust approach');
 }
 if(key==='covertravel')check(active.filter(hitsCover).length===1&&$('native').href.endsWith('/CycleCover.FCStd'),'cover clash');
 if(key==='camphase')check(active.filter(o=>o.key.startsWith('GATappet')).length===8,'cam follower count');
 if(key==='bankservice')check($('native').href.endsWith('/BankService.FCStd')&&active.some(o=>o.key==='GAPathBranchL')&&!active.some(o=>['FlowBranchL','FlowPipeL','GASeatTinL','GASeatTinR','GasBridge','VacLine12'].includes(o.key)),'service replacements');
 if(key==='bankwires')check(active.find(o=>o.key==='FireEnd1').shift[0]===-45&&active.find(o=>o.key==='FireSeal4').shift[0]===45&&active.filter(o=>o.key.startsWith('GAPathWire')).length===4,'revised ignition');
 if(key==='bankfuel')check(active.find(o=>o.key==='GasRailL').shift[0]===-45&&active.find(o=>o.key==='JetCanRF').shift[0]===jetPose.RF[9]+45&&active.find(o=>o.key==='DRegCup').shift[0]===fuelPose.regulator[9],'registered fuel connections');
 if(key==='bankrod')check($('step').href.endsWith('/BankRods.step')&&active.some(o=>o.key==='GAPathLeverEAR')&&active.find(o=>o.key==='GATappetEAR').shift[0]===0,'revised rocker cup');
 if(key==='bankfit')check($('native').href.endsWith('/BankFit.FCStd')&&active.some(o=>o.key==='GAOffsetCrank')&&!active.some(o=>['GACrank','GABreatheBox','InPlenum'].includes(o.key)),'revised bank set');
 if(key==='bankinlet')check(active.find(o=>o.key==='InRunnerL').shift[0]===-45&&active.find(o=>o.key==='InRunnerR').shift[0]===45&&active.some(o=>o.key==='JetCanRF'&&o.spin[5]!==0),'runner and injector positions');
 if(key==='bankcrank')check(!$('angleControl').hidden&&gaPose(active.find(o=>o.key==='GAOffsetCrank'),Math.PI/2)[1]===1,'revised crank movement');
 if(key==='bankbarrel')check(active[0].number==='039 101 301 C'&&$('step').href.endsWith('/BankCylinders.step'),'barrel');
 if(key==='breatherfit')check($('native').href.endsWith('/BreatherFit.FCStd')&&active.some(o=>o.key==='GAPadCap')&&active.some(o=>o.key==='GASeatReturn')&&!active.some(o=>['VacPlenum','VacLine10','TBHousing','AuxGADistributor','GasReturn'].includes(o.key)),'fan-end trial');
 if(key==='towercase')check($('step').href.endsWith('/BreatherPad.step')&&active.filter(o=>o.key.startsWith('GAPadCase')).length===2,'fan-end case halves');
 if(key==='freshplenum')check(active[0].number==='039 133 055 D'&&$('step').href.endsWith('/BreatherIntake.step'),'air distributor');
 if(key==='plugreview')check($('native').href.endsWith('/PlugReview.FCStd')&&active.some(o=>o.key==='GASeatTinR')&&!active.some(o=>plugOmitted.has(o.key)||o.key==='HTPlug4'),'inclined seats');
 if(key==='sparkplug')check(active.every(o=>o.number==='N 017 812 16')&&$('step').href.endsWith('/SparkPlugs.step'),'plug PET');
 if(key==='fillerfit')check($('native').href.endsWith('/FillerFit.FCStd')&&active.some(o=>o.key==='VentCork'&&o.number==='021 115 487'),'breather pad');
 if(key==='vaporlines')check(active.filter(o=>o.key.startsWith('VaporLine')).length===6&&$('step').href.endsWith('/VaporControl.step'),'vent hoses');
 if(key==='sparkfit')check($('native').href.endsWith('/SparkFit.FCStd')&&active.filter(sparkPart).length===97,'ignition context');
 if(key==='distributor')check(active.find(o=>o.key==='DistBody').number==='039 905 205 A'&&$('step').href.endsWith('/Ignition.step'),'GA distributor');
 if(key==='mps')check(active.find(o=>o.key==='MapBody').number==='039 906 051'&&$('step').href.endsWith('/VacuumUnits.step'),'GA pressure sensor');
 if(key==='vacuum')check(active.filter(o=>/^VacLine/.test(o.key)).length===6&&!active.find(o=>o.key==='VacLine11').number&&$('step').href.endsWith('/VacuumLines.step'),'vacuum circuit');
 if(key==='flowfit')check($('native').href.endsWith('/FlowFit.FCStd')&&active.filter(flowPart).length===16,'heater path');
 if(key==='intakefit'||key==='retainer'){
  const nozzle=active.find(o=>o.key==='JetCanLF');
  check(nozzle.shift[0]===jetPose.LF[9]&&nozzle.spin[7]===-.8&&$('native').href.endsWith('/IntakeFit.FCStd'),'installed injector pose');
 }
 if(key==='throttle')check(active.some(o=>o.number==='039 133 062 B')&&$('step').href.endsWith('/Throttle.step'),'throttle links');
 if(key==='branchfit')check($('native').href.endsWith('/BranchFit.FCStd')&&active.find(o=>o.key==='GuideDuctL').shift[0]===guidePose.L[0],'branch registration');
 if(key==='fuelrails')check(partReference(active.find(o=>o.key==='DJetSeal')).includes('assembly P/N')&&active.find(o=>o.key==='DJetRailL').number==='022 133 315 B'&&$('step').href.endsWith('/FuelRails.step'),'rail links');
 if(key==='gahanger')check(active.find(o=>o.key==='HungBrace').number==='039 251 067'&&$('step').href.endsWith('/HungExhaust.step'),'hanger links');
 if(key==='clipdetail')check(active.every(o=>o.number==='999 512 055 02'&&partReference(o).includes('assembly P/N'))&&$('step').href.endsWith('/PumpHardware.step'),'clip links');
 if(shiftStudy()){
  check($('range').max==='4'&&+$('range').value===2,'travel scale');
  $('shaftOffset').value=-4;$('range').value=0;draw();
  check($('trialReadout').textContent.includes(key==='shifttravel'?'0.12 mm':'Interference')&&active.find(o=>o.key==='ShiftBall').shift.some(Boolean),'shift offset');
 }
 if(key==='nose'){$('face').click();check(Math.abs(az+pi/2)<1e-6,'front view')}
 }
 G.value='mountfit';change();await wait();$('range').value=123;draw();
 const sx=k=>active.find(o=>o.key===k).shift[0];
 check(scope.hidden&&$('assemble').hidden,'no explosion on motion slider');
 check(sx('GACrank')===123&&sx('DriveFlangeL')===123&&sx('MountBar')===0&&sx('CVStarInL')===0,'carrier registration');
 check($('step').href.endsWith('/Carrier.step')&&$('native').href.endsWith('/Carrier.FCStd'),'carrier downloads');
 check(partReference(active.find(o=>o.key==='MountBar')).includes('914 375 161 05'),'bar number');
 G.value='corrected';change();await wait();
 check(sx('BrowL')===sx('B03L')&&sx('E03R')===-104&&Math.abs(sx('B07L')+197)<.001&&Math.abs(sx('B03R')-103.873)<.001&&sx('SportRR')===0,'body stations');
 check($('native').href.endsWith('/BodyFit.FCStd')&&$('step').href.endsWith('/Skins.step'),'body download');
 G.value='revisedwheel';change();await wait();
 check($('trialReadout').textContent.includes('+8.82')&&$('step').href.endsWith('/Returns.step'),'revised gap');
 G.value='wheelcheck';change();await wait();
 check($('range').value==='30'&&$('trialReadout').textContent.includes('-1.18'),'camber readout');
 check($('native').href.endsWith('/RearWheelCheck.FCStd')&&$('step').href.endsWith('/Road.step'),'rear inspection downloads');
 const wheel=active.find(o=>o.key==='RubberRR'),[c,s,y,z]=wheel.joint;
 check(Math.abs(691.5*c+66*s+y-691.5)<1e-6&&Math.abs(691.5*s-66*c+z+66)<1e-6&&s>0,'rear hub fixed');
 $('range').value=0;draw();check(wheel.joint[1]===0&&$('trialReadout').textContent.includes('+1.00'),'upright');
 G.value='arms';change();await wait();
 check($('native').href.endsWith('/TrailingArms.FCStd')&&$('step').href.endsWith('/Arms.step'),'arm kit');
 check(partReference(active.find(o=>o.key==='TATubeR')).includes('assembly P/N  914 331 058 03'),'arm number');
 check(partReference(active.find(o=>o.key==='TALinkR')).includes('Porsche P/N  914 331 052 01'),'outer pivot carrier');
 G.value='armfit';change();await wait();
 check($('native').href.endsWith('/PivotComparison.FCStd')&&active.some(o=>o.key==='FitR08R'),'pivot comparison');
 G.value='liftpair';change();await wait();
 check($('native').href.endsWith('/LampFit.FCStd')&&$('step').href.endsWith('/LampMount.step')&&$('guide').href.endsWith('#headlamp-mounts-and-travel'),'lamp files');
 check(active.filter(liftPart).length===45&&active.filter(liftPart).every(o=>!o.base&&views[viewFor(o)][1](o)),'new lamp study');
 check(active.filter(o=>o.row==='P444-44').length===10&&active.filter(o=>o.row==='P444-48').length===10,'pivot fittings');
 for(const index of [0,12,30]){
  $('range').value=index;draw();
  const pose=lampMotion.poses[index],part=k=>active.find(o=>o.key===k);
  check(Math.abs(part('LiftL05R').lid[1]-Math.sin(pose.angle*pi/180))<1e-6,'carrier rotation');
  check(Math.abs(part('L06R').lid[1]-Math.sin(pose.motor[0]*pi/180))<1e-6,'crank rotation');
  check(Math.abs(part('E07L').lid[2]-pose.pod[1]-bodyPose.E07L*part('E07L').lid[0])<1e-6,'cover registration');
  check(part('LiftInnerPinR').lid[1]===0&&$('trialReadout').textContent.includes('No mesh contact'),'fixed pin');
 }
 G.value='sweep';change();await wait();
 check($('native').href.endsWith('/CircuitFit.FCStd')&&$('step').href.endsWith('/WiperSweep.step')&&$('guide').href.endsWith('#wiper-sweep-and-front-circuits'),'sweep files');
 check(active.filter(bladePart).length===12&&+$('range').max===72,'blade controls');
 for(const i of [0,19,36,55,72]){
  $('range').value=i;draw();
  const p=k=>active.find(o=>o.key===k),v=bladeMotion.poses[i];
  check(p('G01').shift[0]===-104&&p('G02').shift[0]===-104,'screen position');
  check(p('SweepLipR').spin[1]===v.bladeR[1]&&p('SweepArmL').shift[2]===v.armL[11]&&p('WipeTie').shift[1]===wiperMotion.poses[i].tie[10]&&gl.getError()===0,'blade animation');
 }
 check(catalog.filter(circuitPart).length===43&&catalog.filter(circuitPart).every(o=>!o.base&&views[viewFor(o)][1](o)),'all circuit part links');
 G.value='fuelrun';change();await wait();
 check($('step').href.endsWith('/FrontCircuits.step')&&active.some(o=>o.key==='PortRear')&&!active.some(o=>o.key==='TubC05'),'fuel passages');
 G.value='cowlbay';change();await wait();
 check($('native').href.endsWith('/CowlBay.FCStd')&&$('step').href.endsWith('/CowlServices.step')&&$('guide').href.endsWith('#front-compartment-services'),'service files');
 check(active.filter(cowlPart).length===41&&active.filter(cowlPart).every(o=>!o.base&&views[viewFor(o)][1](o))&&!active.some(o=>o.key==='U02'),'cowl alternatives');
 G.value='wiperfit';change();await wait();
 check(!active.some(o=>o.key==='U18')&&+$('range').max===72&&$('sliderTitle').textContent==='Crank','wiper controls');
 for(const i of [0,18,36,72]){
  $('range').value=i;draw();
  const p=k=>active.find(o=>o.key===k),v=wiperMotion.poses[i];
  check(p('U01').shift[0]===-104&&p('WipeFrame').shift[0]===0,'fixed cowl and rail');
  check(p('WipeRod').spin[3]===v.link[3]&&p('WipeTie').shift[1]===v.tie[10]&&p('WipeLeverR').shift[2]===v.right[11],'inclined wiper motion');
  check($('trialReadout').textContent.includes('spindle')&&gl.getError()===0,'wiper readout');
 }
 G.value='fuelbay';change();await wait();
 check($('native').href.endsWith('/FuelBay.FCStd')&&$('step').href.endsWith('/FuelTank.step')&&$('guide').href.endsWith('#fuel-tank-and-filler'),'fuel files');
 check(active.filter(fuelPart).length===43&&active.filter(fuelPart).every(o=>!o.base&&views[viewFor(o)][1](o)),'fuel study');
 check(active.find(o=>o.key==='U02').shift[0]===-104&&active.find(o=>o.key==='FuelExpansion').number==='914 201 083 10','fuel bay datum and number');
 G.value='sparefit';change();await wait();
 check($('native').href.endsWith('/SpareBay.FCStd')&&$('step').href.endsWith('/SpareFit.step')&&$('guide').href.endsWith('#front-tow-bracket-and-spare-wheel'),'stow files');
 check(active.filter(stowPart).length===10&&!active.some(o=>o.key==='F04')&&active.filter(stowPart).every(o=>!o.base&&views[viewFor(o)][1](o)),'spare alternatives');
 G.value='frontbay';change();await wait();
 check($('native').href.endsWith('/FrontBayFit.FCStd')&&$('step').href.endsWith('/FrontBay.step')&&$('guide').href.endsWith('#front-trunk-floor-and-lamp-wells'),'bay links');
 check(active.filter(bayPiece).length===15&&active.filter(bayPiece).every(o=>!o.base&&(o.number||o.row==='S24')&&views[viewFor(o)][1](o)),'bay PET');
 G.value='lampfit';change();await wait();
 check(active.filter(rightLamps).every(o=>Math.abs(o.shift[0]-bodyPose[o.key])<.001),'closed lamp registration');
 G.value='crosspanel';change();await wait();
 check($('native').href.endsWith('/NoseFit.FCStd')&&$('step').href.endsWith('/NosePanel.step')&&$('guide').href.endsWith('#front-cross-panel'),'cross panel links');
 check(active.filter(o=>o.row==='P298-61').length===9&&active.filter(nosePiece).every(o=>!o.base&&o.number&&viewFor(o)==='crosspanel'),'nose PET');
 G.value='hoodtrace';change();await wait();
 check($('native').href.endsWith('/TraceMotion.FCStd')&&$('step').href.endsWith('/HingeTrace.step')&&$('guide').href.endsWith('#hinge-profile'),'trace links');
 check(active.filter(o=>o.key.startsWith('TraceArm')&&o.lid[1]>.8).length===2&&!active.some(o=>o.key.startsWith('HingeArm')),'arm replacement');
 for(const [a,label] of [[62,'No overlap'],[72,'No overlap'],[74,'Hinges touch'],[76,'Hinges + lid']]){
  $('range').value=traceMotion.poses.findIndex(p=>p.angle===a);draw();
  check($('trialReadout').textContent.includes(label),'revised contact '+a);
 }
 G.value='lowerlock';change();await wait();
 check($('native').href.endsWith('/Release.FCStd')&&$('step').href.endsWith('/Release.step')&&$('guide').href.endsWith('#lower-hood-lock'),'lower lock links');
 check(active.every(o=>viewFor(o)==='lowerlock'&&o.number&&!o.base),'lower lock identification');
 G.value='hoodopen';change();await wait();
 check($('native').href.endsWith('/HoodMotion.FCStd')&&$('guide').href.endsWith('#hood-opening'),'motion links');
 check($('trialReadout').textContent.includes('60°')&&active.filter(o=>o.lid[1]>.8).length===16,'lid initial angle');
 check(active.find(o=>o.key==='G01').shift[0]===-104,'glass registration');
 for(const [angle,label] of [[0,'No overlap'],[62,'Hinges touch'],[76,'Hinges + lid']]){
  $('range').value=hoodMotion.poses.findIndex(p=>p.angle===angle);draw();
  check($('trialReadout').textContent.includes(label),'contact '+angle);
  const [c,s,x,z]=active.find(o=>o.key==='FitE05').lid,[a,,b]=hoodMotion.axis;
  check(Math.abs(a*c+b*s+x-a)+Math.abs(b*c-a*s+z-b)<.0001,'stationary axis');
 }
 G.value='hood';change();await wait();
 check(active.every(o=>!o.lid[1]),'clear motion');
 check($('native').href.endsWith('/HoodFit.FCStd')&&$('step').href.endsWith('/HoodDetail.step')&&$('guide').href.endsWith('#front-lid-hardware'),'hood links');
 check(active.filter(hoodPiece).every(o=>!o.base&&viewFor(o)==='hood'&&o.number),'hood references');
 G.value='drains';change();await wait();
 check($('native').href.endsWith('/DrainFit.FCStd')&&active.filter(drainPiece).every(o=>viewFor(o)==='drains'&&partReference(o).includes('Provisional')),'drain references');
 G.value='gutter';change();await wait();
 check($('native').href.endsWith('/GutterFit.FCStd')&&$('step').href.endsWith('/Gutter.step')&&$('guide').href.endsWith('#front-trunk-seals'),'gutter links');
 check(active.find(o=>o.key==='U01').shift[0]===bodyPose.U01,'scuttle registration');
 check(active.filter(gutterPart).every(o=>!o.base&&viewFor(o)==='gutter'&&o.number),'seal references');
 G.value='boge';change();await wait();
 check($('native').href.endsWith('/Boge.FCStd')&&$('step').href.endsWith('/Boge.step')&&$('guide').href.endsWith('#boge-rear-dampers'),'damper links');
 check(active.every(o=>!o.base&&viewFor(o)==='boge'&&o.number),'damper references');
 G.value='sway';change();await wait();
 check($('native').href.endsWith('/SwayComparison.FCStd')&&$('step').href.endsWith('/RearSway.step')&&$('guide').href.endsWith('#rear-stabilizer'),'sway links');
 check(active.every(o=>!o.base&&viewFor(o)==='sway'&&o.number),'sway references');
 for(const o of active.filter(o=>o.turnZ))check(chunks[o.i]===chunks[catalog.find(p=>p.key==='ShockPin'+o.key.slice(-1)).i],'pin reuse');
 G.value='rearhardware';change();await wait();
 check($('native').href.endsWith('/RearHardware.FCStd')&&$('step').href.endsWith('/RearHardware.step')&&$('guide').href.endsWith('#rear-suspension-hardware'),'hardware links');
 check(active.every(o=>!o.base&&hardwareViews.includes(viewFor(o))&&o.number),'hardware references');
 G.value='rearcar';change();await wait();
 check(active.filter(rearModule).length===94&&active.filter(outerPart).length===17&&active.filter(crownFit).length===2&&!active.some(o=>/^(TAEnd|TALink|JigR08|TubR06|R07|R08)/.test(o.key)),'rear module substitutions');
 check($('native').href.endsWith('/RearModule.FCStd')&&$('step').href.endsWith('/OuterMounts.step')&&$('guide').href.endsWith('#outer-mount-fit'),'outer mount links');
 G.value='axlepivots';change();await wait();
 check($('native').href.endsWith('/PivotAssembly.FCStd')&&$('step').href.endsWith('/AxlePivots.step')&&$('guide').href.endsWith('#rear-pivot-fit'),'pivot links');
 check(active.filter(pivotFitPart).length===7&&active.filter(pivotFitPart).every(o=>!o.base&&o.number&&viewFor(o)==='axlepivots')&&!active.some(o=>o.key.startsWith('TAEnd')),'pivot replacement');
 G.value='mountcheck';change();await wait();
 check($('native').href.endsWith('/MountComparison.FCStd')&&$('step').href.endsWith('/Mounts.step')&&$('guide').href.endsWith('#rear-mount-study'),'study links');
 check(active.filter(mountStudy).every(o=>!o.base&&viewFor(o)==='mountcheck'&&o.number),'mount references');
 G.value='armrail';change();await wait();
 check($('native').href.endsWith('/ArmRail.FCStd'),'rail comparison');
 G.value='enddisc';change();await wait();
 check($('native').href.endsWith('/RearCorner.FCStd')&&$('step').href.endsWith('/WheelEnds.step'),'assembled corner download');
 G.value='wheelends';change();await wait();
 check($('native').href.endsWith('/WheelEnds.FCStd')&&$('step').href.endsWith('/WheelEnds.step'),'carrier downloads');
 check(partReference(active.find(o=>o.key==='WESeatL')).includes('assembly P/N  914 331 057 03'),'partial arm');
 check(active.filter(o=>o.number==='900 075 078 03').length===4&&active.filter(o=>o.number==='900 027 015 03').length===4,'retainer hardware');
 G.value='shimkit';change();await wait();
 check($('native').href.endsWith('/ShimKit.FCStd')&&$('step').href.endsWith('/ShimKit.step'),'kit downloads');
 check(active.filter(o=>o.number==='900 074 192 01').length===6&&active.filter(o=>o.number==='PCG 331 520 00').length===6,'axle kit quantities');
 check(partReference(active.find(o=>o.key==='CamShim3')).includes('914 331 533 04'),'shim number');
 G.value='strut';change();await wait();
 check($('native').href.endsWith('/Strut.FCStd')&&$('step').href.endsWith('/Strut.step'),'spring downloads');
 check(partReference(active.find(o=>o.key==='StrutCoil')).includes('914 333 901 00')&&partReference(active.find(o=>o.key==='StrutNut')).includes('unconfirmed'),'spring part numbers');
 G.value='tubfit';change();await wait();
 check(sx('SeatShellL')===-135&&sx('C17RO')===-135&&Math.abs(sx('C12')+282)<.01&&sx('RegBar')===0,'cabin datum');
 check($('native').href.endsWith('/CabinDrive.FCStd')&&$('step').href.endsWith('/Tub.step'),'cabin downloads');
 check(!active.some(o=>cabinOmit.has(o.key)||['RegWall','RegRailL','RegRailR'].includes(o.key)),'duplicate cabin parts');
 G.value='datumwall';change();await wait();check(sx('SeatShellL')===0&&sx('C12')===0,'restore original cabin');
 G.value='mounted';change();await wait();
 check($('native').href.endsWith('/MountedDrive.FCStd')&&$('step').href.endsWith('/Datums.step'),'registered downloads');
 check(!active.some(o=>['TailCase','GACaseL','GACaseR'].includes(o.key))&&active.some(o=>o.key==='ForkCover'),'no duplicate castings');
 G.value='mountcompare';change();await wait();$('range').value=123;draw();
 check(sx('RegBar')===123&&sx('RegCaseR')===0&&$('trialReadout').textContent.includes('Plate offset 123'),'plate separation');
 check(partReference(active.find(o=>o.key==='RegBar')).includes('914 375 161 05'),'registered bar number');
 G.value='tailfit';change();await wait();$('range').value=37;draw();
 check(sx('ForkCover')===37&&sx('HangBoltR')===0&&$('trialReadout').textContent.includes('Contact 0.0'),'rear contact');
 check($('step').href.endsWith('/Transmission.step')&&$('native').href.endsWith('/Transmission.FCStd'),'rear study downloads');
 check(partReference(active.find(o=>o.key==='HangTubeL')).includes('assembly P/N  914 375 025 00'),'rear sleeve number');
 check(partReference(active.find(o=>o.key==='HangBoltR')).includes('900 082 044 02'),'rear bolt number');
 G.value='tailfloor';change();await wait();$('range').value=123;draw();
 check(sx('ForkCover')===123&&sx('DriveFlangeL')===123&&sx('R05')===0&&sx('HangChannel')===0,'tail position');
 G.value='wallfit';change();await wait();$('range').value=123;draw();
 check($('trialReadout').textContent.includes('55.0 mm')&&sx('GAFanWheel')===123&&sx('MountWall')===0,'rim sample');
 G.value='cooling';change();await wait();
 check($('range').max==='300'&&$('trialReadout').hidden,'restore explode');
 check(active.every(o=>!o.base&&viewFor(o)==='cooling')&&$('step').href.endsWith('/Cooling.step')&&$('native').href.endsWith('/Cooling.FCStd'),'cooling study');
 check(partReference(active.find(o=>o.key==='GAFanWheel')).includes('unconfirmed'),'fan GA reference');
 check(partReference(active.find(o=>o.key==='GAStatBody')).includes('021 119 159 A'),'thermostat number');
 G.value='airspace';change();await wait();$('range').value=100;draw();
 check(active.find(o=>o.key==='C05').shift[0]===-430&&active.find(o=>o.key==='GAFanWheel').shift[0]===0,'wall explosion');
 G.value='cooler';change();await wait();
 check(active.every(o=>!o.base)&&$('step').href.endsWith('/Cooler.step'),'cooler bench');
 G.value='oilpump';change();await wait();$('range').value=100;draw();
 check($('step').href.endsWith('/Open914.step.gz'),'restore car download');
 const pumpShift=k=>active.find(o=>o.key==='GAPump'+k).shift[0];
 check(pumpShift('Body')<pumpShift('Drive')&&pumpShift('Drive')<pumpShift('Lid'),'pump explosion');
 check(partReference(catalog.find(o=>o.key==='GASumpCap')).includes('unconfirmed'),'unconfirmed GA nut');
 check(partReference(catalog.find(o=>o.key==='GAFilterBase')).includes('assembly P/N'),'filter baseplate');
 G.value='follower';change();await wait();$('range').value=100;draw();
 check(active.find(o=>o.key==='GAPushIAR').shift[2]===38,'pushrod withdrawal');
 check(partReference(catalog.find(o=>o.key==='GACamGear')).includes('assembly P/N'),'cam parent');
 check(partReference(catalog.find(o=>o.key==='GATubeIAR')).includes('unconfirmed'),'tube applicability');
 G.value='valves';change();await wait();
 $('range').value=100;draw();
 const travel=k=>active.find(o=>o.key===k).shift[1];
 check(travel('GAHeadR')===0&&travel('GAInsertIAR')<0&&travel('GAGuideIAR')>0,'valve withdrawal');
 G.value='crank';change();await wait();
 const pin=k=>active.find(o=>o.key===k).joint;
 for(const [deg,y] of [[90,-40.401],[180,-71],[360,0]]){
   $('crankAngle').value=deg;$('crankAngle').oninput();
   check(Math.abs(pin('GAPinRF')[2]-y)<.03&&Math.abs(pin('GAPinLF')[2]+y)<.03,'pin travel');
   const [c,s,v,w]=pin('GARodRF');
   check(Math.abs(c*166.5+v-166.5-pin('GAPinRF')[2])<.001&&Math.abs(s*166.5+w)<.001,'rod closure')
 }
 G.value='structure';change();await wait();
 check($('angleControl').hidden,'angle only in component views');
 const repaired=active.filter(o=>o.evidence==='cad/seams/README.md');
 check(catalog.filter(o=>o.evidence==='cad/cabin/README.md').length===89,'cabin parts');
 check(partReference(catalog.find(o=>o.key==='GAPistonRF')).includes('assembly P/N'),'piston kit');
 check(partReference(catalog.find(o=>o.key==='GACaseL')).includes('unconfirmed'),'case number');
 check(catalog.find(o=>o.key==='GAValveIAR').number==='039 109 601 G','inlet valve');
 check(catalog.find(o=>o.key==='GAValveEAR').number==='039 109 611 L','exhaust valve');
 check(partReference(catalog.find(o=>o.key==='GAInsertIAR')).includes('assembly P/N'),'seat reference');
 check(catalog.find(o=>o.key==='GACrank').number==='039 105 101 A','GA crank');
 check(catalog.filter(drivePart).length===210,'drivetrain');
 check(partReference(catalog.find(o=>o.key==='CVStarOutL')).includes('assembly P/N'),'joint parent');
 check(catalog.find(o=>o.key==='DriveSealL').number==='999 113 183 40','output seal');
 check(catalog.filter(controlsPart).length===74,'controls');
 for(const key of ['WinderKnobL','ReleasePivotR','GasPin','ShiftDoubler'])check(partReference(catalog.find(o=>o.key===key)).includes('assembly P/N'),key+' parent');
 check(partReference(catalog.find(o=>o.key==='TachNeedle')).includes('assembly P/N'),'gauge parent');
 check(glass(catalog.find(o=>o.key==='TachLens')),'instrument lens');
 check(repaired.length===11&&repaired.every(o=>o.category==='image reference CAD'),'seam evidence');
 G.value='signal';change();await wait();
 const rect=canvas.getBoundingClientRect(),center={clientX:rect.left+rect.width/2,clientY:rect.top+rect.height/2};
 hover(center);check(!tip.hidden&&tip.textContent.includes('914 631 934 11')&&tip.textContent.includes('Domed'),'lens tooltip');
 check(hitValid&&draw(center)===active[0],'cached id');canvas.onpointerleave();check(tip.hidden,'leave');
 G.value='driver';change();await wait();
 check(active.filter(o=>o.key.endsWith('FoamL')).length===5,'five foam pieces');
 check(active.filter(o=>o.key==='SeatShellL').length===1,'continuous driver shell');
 check(catalog.find(o=>o.key==='StockRoller').category==='Human reviewed CAD','roller review');
 check(partReference(catalog.find(o=>o.key==='CaliperInL')).includes('914 351 425 00'),'left caliper');
 G.value='universal';change();await wait();
 check(active.every(o=>partReference(o).includes('assembly P/N')&&o.number==='930 347 025 02'),'joint reference');
 G.value='handwheel';change();await wait();
 check(partReference(active.find(o=>o.key==='HornPad')).includes('unconfirmed'),'pad reference');
 G.value='spindle';change();await wait();
 check(active.find(o=>o.key==='StrutL').number==='914 341 081 05','late spindle');
 G.value='leftsill';change();await wait();
 check(active.every(o=>o.key.endsWith('L'))&&active.find(o=>o.key==='B11L').number==='914 503 125 10','left cover');
 G.value='sillpin';change();await wait();
 check(active.every(o=>partReference(o).includes('assembly P/N')&&o.number==='999 591 550 40'),'rivet number');
 $('range').value=70;draw();check(active.find(o=>o.key==='SillDrive1L').shift[2]>active.find(o=>o.key==='SillRivet1L').shift[2],'drive pin released');
 G.value='hatch';change();await wait();
 check(active.filter(o=>o.key.startsWith('Letter')&&partReference(o).includes('assembly P/N')).length===7,'grille letters');
 $('range').value=57;draw();check(active.find(o=>o.key==='B13').shift[2]===0,'lid explode');
 check(active.find(o=>o.key==='B14').shift[2]>0,'mesh lift');
 G.value='rearbumper';change();await wait();
 check(active.find(o=>o.key==='B08').lo[1]<0,'left tow plug');
 G.value='cowl';change();await wait();
 check(active.find(o=>o.key==='U01').number==='914 503 057 10','cowl part number');
 check(partReference(active.find(o=>o.key==='U02')).includes('unconfirmed'),'trough reference');
 G.value='surround';change();await wait();
 const screenPart=k=>active.find(o=>o.key===k);
 check(active.every(o=>o.category==='image reference CAD'),'frame evidence');
 check(['U03','U04'].every(k=>screenPart(k).color==='#b93b2e'),'body finish');
 check(['G03L','G04','G05R','G06'].every(k=>screenPart(k).color==='#d3d8d9'),'reveal finish');
 check(partReference(screenPart('G45L')).includes('assembly'),'seal parent');
 check(screenPart('PostRailL').number==='914 531 823 11'&&screenPart('PostRailR').number==='914 531 824 11','post sides');
 G.value='windshield';change();await wait();
 hover(center);check(!tip.hidden&&tip.textContent.includes('914 541 101 10'),'windshield tooltip');
 check(active.every(o=>o.category==='image reference CAD'),'glass evidence');
 G.value='service';change();await wait();check(active.filter(o=>glass(o)&&!dialLens(o)).length===6&&active.filter(dialLens).length===3,'glass');
 check(!gl.isEnabled(gl.BLEND)&&gl.getParameter(gl.DEPTH_WRITEMASK),'render state');
 check(category.options.length===7,'six CAD categories plus all');
 for(const name of categories){
  category.value=name;category.onchange();await wait();
  const list=catalog.filter(o=>o.category===name),expected=list.filter(views[G.value][1]);
  check(active.length===expected.length&&expected.every(o=>active.includes(o)),name+' geometry');
  check($('list').childElementCount===list.length,name+' list');
  check($('loading').hidden===(expected.length>0),name+' empty state');
 }
 $('reset').click();await wait();check(active.length===1782&&!category.value,'reset category');
 G.value='roofunder';change();await wait();check(el<0,'underside pose');
 category.value='image reference CAD';category.onchange();await wait();check(active.length===9&&active.every(o=>roofKeys.has(o.key)),'roof studies');
 G.value='trunk';change();await wait();category.value='image reference CAD';category.onchange();await wait();
 check(active.length===catalog.filter(o=>trunkKeys.has(o.key)&&o.category===category.value).length,'rear studies');$('filter').value='view';listing();check($('list').childElementCount===active.length,'rear list');
 $('list').firstChild.click();await wait();check($('meta').textContent.includes('image reference CAD')&&$('report').href.includes(pick.key),'evidence');
 $('filter').value='all';G.value='service';$('reset').click();await wait();
 $('query').value="411407075B";listing();check($('list').childElementCount===2,'search');$('list').firstChild.click();await wait();$('isolate').click();await wait();check(active.length===1,'isolate');$('back').click();await wait();check(active.length===1782,'return');
 G.value='front';change();await wait();$('range').value=52;draw();check(gl.getError()===0,'gl error');
 document.querySelector('h1').textContent='PASSED · '+catalog.length
})().catch(e=>document.querySelector('h1').textContent='FAILED '+e.message)
</script>"""
target = root / 'build/master-test.html'
target.parent.mkdir(exist_ok=True)
target.write_text(page.replace('src="', 'src="../viewer/').replace('</html>', test + '</html>'), encoding="utf8")
print("Open", target, "in a WebGL 2 browser. The header should show PASSED and the item count.")
