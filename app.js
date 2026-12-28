'use strict';
// The HTML, script and model are self-contained. No part data leaves the browser.
const $=s=>document.getElementById(s),canvas=document.querySelector('canvas'),G=$('group'),pi=Math.PI;
const gh='https://github.com/TK0130/Open-914',branch='main',base=gh+'/tree/'+branch;
$('repo').href=base;$('bom').href=base+'/bom/README.md';$('guide').href=base+'/cad/master/README.md';
for(const [id,ext] of [['native','FCStd'],['step','step.gz']])$(id).href='https://raw.githubusercontent.com/TK0130/Open-914/refs/heads/'+branch+'/cad/master/Open914.'+ext;
// The repository stores the lossless gzip. Hand normal clicks a plain STEP.
$('step').onclick=async e=>{
 if(!e.currentTarget.href.endsWith('.gz')||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
 e.preventDefault();
 const link=e.currentTarget,caption=link.textContent;
 if(link.getAttribute('aria-busy')==='true')return;
 link.setAttribute('aria-busy','true');link.textContent='STEP …';
 try{
  const response=await fetch(link.href);
  if(!response.ok)throw Error(response.statusText);
  const url=URL.createObjectURL(await new Response(response.body.pipeThrough(new DecompressionStream('gzip'))).blob());
  const save=document.createElement('a');
  save.href=url;save.download='Open914.step';
  document.body.appendChild(save);save.click();save.remove();
  setTimeout(()=>URL.revokeObjectURL(url),60000);
 }catch(error){
  location.assign(gh+'/blob/'+branch+'/cad/master/Open914.step.gz');
 }finally{link.removeAttribute('aria-busy');link.textContent=caption}
};
const byGroup=g=>o=>o.group===g,brakes=o=>o.base&&['Front brakes','Rear brakes','Front bearings','Front calipers and shields'].includes(o.group),
 body=o=>o.base&&!gaPart(o)&&!drivePart(o)&&o.evidence!=='cad/cabin/README.md'&&(o.evidence!=='cad/controls/README.md'||/^(C03|G3[34][LR])$/.test(o.key))&&!brakes(o)&&!['Road wheels','Seats','Steering column','Steering rack','Front suspension'].includes(o.group);
const glass=o=>dialLens(o)||/^(G01|G07|G1[01][LR])$/.test(o.key);
const noseKeys=new Set(['E01L','E01R','E05','E06','E07L','E07R','BrowL','BrowR','U01',
 'F03','F07L','F07R','B01','B02','B03R','B03L','B04R','B04L','B09',...Array.from({length:18},(_,i)=>String(i+1).padStart(2,"0")).flatMap(i=>['L'+i+'L','L'+i+'R'])]);
const bumperKeys=new Set(['B01','B02','B03L','B03R','B04L','B04R','B09']);
const windshieldKeys=new Set('G01 G02 G03L G03R G04 G05L G05R G06'.split(' '));
const cowlKeys=new Set([...windshieldKeys,...'U01 U02 U03 U04 E05 E01L E01R'.split(' ')]);
const surroundKeys=new Set([...windshieldKeys,...'U03 U04 G38 G45L G45R PostRailL PostRailR'.split(' ')]);
const screenFit=new Set([...surroundKeys,...'U01 U02 E10 E11'.split(' ')]);
const cornerFit=new Set([...screenFit,...'G10L G11L G12L G13L E12L E13L'.split(' ')]);
const roofKeys=new Set('E10 E11 E12L E12R E13L E13R E14L E14R G39'.split(' '));
const fittedRoof=new Set([...roofKeys,...'U03 U04 U07 U08 U09 U10 U12L U12R U13L U13R U17L U17R G01 G02 G03L G03R G04 G05L G05R G06 G07 G08 G10L G10R G11L G11R G12L G12R G13L G13R G14L G14R G37L G37R G38 G40L G40R G41L G41R G42L G42R G43 G44 G45L G45R PostRailL PostRailR'.split(' ')]);
const sill=o=>/^(C0[6-9]|C10|B11|B12)[LR]$/.test(o.key)||o.group==='Rocker hardware';
const hatchKeys=new Set('B13 B15 B16L B16R B18L B18R B19 B20L B20R B21L B21R SpringL SpringR LidHook LetterP LetterO LetterR LetterS LetterC LetterH LetterE B14 B17L B17R'.split(' '));
const rearBumper=new Set('B05 B06 B07L B07R B08 B10'.split(' '));
const trunkKeys=new Set([...hatchKeys,...rearBumper,...'E02L E02R E08 E09 R04 L19L L19R L20L L20R L21L L21R'.split(' ')]);
const category=$('category');
const categories=['Tested CAD','Human reviewed CAD','Reverse engineered CAD','3D Scanned CAD','image reference CAD','Crude placeholder'];
for(const label of categories){
 const count=catalog.filter(o=>o.category===label).length;
 category.add(new Option(label+' · '+count,label));
}
const matches=o=>!category.value||o.category===category.value;
const axlePart=o=>['Front suspension','Steering rack','Steering column'].includes(o.group);
const frontHub=o=>o.group==='Front brakes'||o.group==='Front bearings';
const cornerBrake=o=>o.group==='Front calipers and shields'&&o.key.endsWith('L');
const plate=o=>/^(Splash|ShieldBolt|ShieldLock)/.test(o.key);
const coolingGroups=['GA impeller','GA fan housing','GA thermostat','GA air flaps','GA cylinder tins'];
const airPart=o=>coolingGroups.includes(o.group);
const airViews=['cooling','airfit','airspace','fan','housing','flaps','thermostat','tin'];
const gaPart=o=>o.evidence==='cad/ga/README.md'&&o.base;
const valvePart=o=>o.group==='GA valve gear';
const camPart=o=>o.group==='GA camshaft';
const pushPart=o=>o.group==='GA pushrods';
const armPart=o=>o.group==='GA rockers';
const oilPart=o=>['GA oil pump','GA oil filter','GA oil pressure','GA strainer','GA temperature sender'].includes(o.group);
const gaMoving=o=>['GA crankshaft','GA piston group'].includes(o.group);
const drivePart=o=>o.evidence==='cad/drive/README.md';
const support=o=>o.key.startsWith('Mount')&&o.evidence==='cad/ga/README.md';
const carrierViews=['carrier','isolators','bar','outermount','lowerwall','mountfit','wallfit'];
const rearMount=o=>['Transmission mounts','Gearbox fork','Rear floor support'].includes(o.group);
const rearMountViews=['transmount','transend','transcore','fork','tailfit','tailfloor'];
const mainView=G;
const corrected=(G=mainView)=>['boxcar','portcar'].includes(G.value)||circuitViews.includes(G.value)||serviceViews.includes(G.value)||fuelViews.includes(G.value)||liftViews.includes(G.value)||['lampfit','hoodtrace','nosecheck','hoodopen','pullroute','gutter','gutterfit','corrected','doorstations','consolefit','archfit','revisedwheel','newrail'].includes(G.value);
const bodyTrial=o=>Object.hasOwn(bodyPose,o.key)||/^Fit[EUR]/.test(o.key);
const wheelTest=()=>['wheelcheck','railcheck','revisedwheel','newrail'].includes(G.value);
const strutPart=o=>o.group==='Rear spring'||o.group==='Rear damper mount';
const opening=()=>lifting()||['hoodopen','hoodtrace'].includes(G.value);
const lidStudy=()=>lifting()?lampMotion:G.value==='hoodtrace'?traceMotion:hoodMotion;
const traceKeys=new Set([...traceMotion.fixed,...traceMotion.moving,'HingePinR','HingePinL']);
const liftViews=['lamptravel','liftpair','pivotinner','pivotouter','liftpod'];
const circuitViews=['sweep','bladeparts','distribution','drainfit','washroute','tankloops','fuelrun','circuits'];
const circuitGroups=['Windshield wiper arms','Windshield blades','Fresh air distribution','Plenum drains','Washer system','Tunnel fuel lines','Tunnel apertures'];
const circuitPart=o=>circuitGroups.includes(o.group);
const bladePart=o=>circuitGroups.slice(0,2).includes(o.group);
const ductPart=o=>['Fresh air distribution','Plenum drains'].includes(o.group);
const serviceViews=['cowlbay','airintake','airfan','wipers','wiperfit','wiperparts','washer','pipes','fuelfit'];
const serviceGroups=['Air inlet box','Fresh air blower','Wiper frame','Wiper linkage','Washer bottle','Fuel tank fittings'];
const cowlPart=o=>serviceGroups.includes(o.group);
const intakePart=o=>['Air inlet box','Fresh air blower'].includes(o.group);
const wipePart=o=>['Wiper frame','Wiper linkage'].includes(o.group);
const wiping=()=>G.value==='sweep'||G.value==='wipers'||G.value==='wiperfit';
const neutralSpin=[1,0,0,0,1,0,0,0,1];
const fuelViews=['fuelbay','fueltank','fuelmount','filler','fuelsender','fuelcheck','fuelshaft'];
const fuelGroups=['Fuel storage','Filler and vent','Tank sender','Tank retention'];
const fuelPart=o=>fuelGroups.includes(o.group);
const fuelColumn=['ColumnBoot','LowerShaft','ColumnBearing','CardanLowerIn','CardanLowerOut','CardanLowerSpider','Intermediate','Coupling','Rack'];
const spareViews=['sparefit','spareclamp','towfit','stowfloor','stowcompare'];
const liftGroups=['Lamp mounting panels','Lamp pivots','Lamp pivot hardware','Moving headlamps'];
const spareGroups=['Spare wheel installation','Spare wheel panels','Front tow attachment'];
const liftPart=o=>liftGroups.includes(o.group);
const stowPart=o=>spareGroups.includes(o.group);
const liftDrive=o=>/^(L0[6-9]|L1[23]|E07|Brow|BayRail|TroughStep|BayDrainInner|BayDrainOuter|F05)[RL]$/.test(o.key);
const pivotView=(o,tag)=>o.key==='LiftWellR'||o.key==='LiftL05R'||o.key.startsWith('Lift'+tag)&&o.key.endsWith('R');
const lifting=()=>['lamptravel','liftpair'].includes(G.value);
const bayViews=['frontbay','baypan','lampwell','baybrace','lampfit','baycable'];
const bayGroups=['Spare wheel floor','Lamp wells','Lamp drains','Front corner reinforcements','Lamp well cable route'];
const bayPiece=o=>bayGroups.includes(o.group);
const rightWell=o=>bayPiece(o)&&o.key.endsWith('R')&&o.group!=='Front corner reinforcements';
const rightLamps=o=>/^L(0[1-9]|1[0-3])R$/.test(o.key);
const noseViews=['crosspanel','nosecheck','lockseat','nosebare','noseplug'];
const nosePiece=o=>['Nose pressing','Nose plugs','Lock saddle','Lock screws'].includes(o.group);
const traceViews=['hoodtrace','tracehinge'];
const releaseViews=['lowerlock','lockpair','pullroute','hoodsprings','springend'];
const releasePiece=o=>['Lower hood lock','Front release cable','Front hood assistance'].includes(o.group);
const openingKeys=new Set([...hoodMotion.fixed,...hoodMotion.moving,'HingePinR','HingePinL']);
const hoodViews=['hoodopen','hood','hoodframe','hoodhinge','hoodlatch','hoodbed','gutterfit','drains','drainpipe'];
const hoodPiece=o=>['Hood pressing','Front lid hinges','Front lid latch'].includes(o.group);
const drainPiece=o=>o.group==='Headlamp drains';
const gutterViews=['gutter','lidseal','trough','sealprofile','divider'];
const gutterPart=o=>['Front lid seal','Front rain gutter','Front bulkhead seal'].includes(o.group);
const gutterFrame=o=>gutterPart(o)||['FitE01R','FitE01L','E07R','E07L','U01','F04'].includes(o.key);
const bogeViews=['boge','damper','damperfoot','damperhead'];
const bogePart=o=>o.group==='Boge dampers';
const swayViews=['sway','swaybar','swaylinks','swayjoint','swaysocket','swaymount','swayplates','swaystrap'];
const swayPart=o=>['Rear stabilizer','Sway links','Sway supports','Sway pin comparison'].includes(o.group);
const hardwareViews=['rearhardware','shockpin','pinball','shocknut','pivotlocks','pivotnut'];
const hardwarePart=o=>['Lower shock hardware','Pivot hardware'].includes(o.group);
const jigViews=['mountcheck','mountleft','mountprofile','mountpad','mountboss','mountpair'];
const mountStudy=o=>o.group==='Rear mount trial';
const koni=o=>['Koni front inserts','Koni rear dampers'].includes(o.group);
const pressureStudy=o=>['Brake pressure regulator','Brake tunnel line','Front distribution','Rear distribution','Front L brake hose','Front R brake hose','Rear L brake hose','Rear R brake hose'].includes(o.group);
const regulatorBody=o=>o.group==='Brake pressure regulator';
const banjoSet=o=>['HPMaster','HPBanjo','HPSeal10','HPSeal12','HPEye','HPLeftA','HPRightA'].includes(o.key);
const brakeMaster=o=>o.group==='Brake master cylinder';
const brakeTank=o=>o.group==='Brake fluid reservoir';
const feedTube=o=>o.group==='Reservoir connecting lines';
const warningContact=o=>brakeMaster(o)&&/^HM(Contact|ORing|Pin|Insulator|Blade|Hood)$/.test(o.key);
const pushRod=o=>brakeMaster(o)&&/^HM(Rod|Nut|Stop|Eye|Bellows)$/.test(o.key);
const filler=o=>brakeTank(o)&&/^HF(Cap|Gasket|Basket)$/.test(o.key);
const strapSet=o=>brakeTank(o)&&/^HF(Strap|Speed|Washer|Fix)/.test(o.key);
const releasePart=o=>o.group==='Handbrake release';
const parkingCable=o=>o.group==='Parking brake cables';
const brakeControl=o=>o.group==='Rear brake controls';
const shield=o=>o.group==='Rear brake shield';
const raisedWheel=o=>o.group==='Rear wheel pressing';
const completeCal=o=>brakeControl(o)||rearBrake(o)||caliper(o)&&!o.key.startsWith('RCBodyIn');
const completeEnd=o=>completeCal(o)||raisedWheel(o)||shield(o)||/^RearDisc[LR]$/.test(o.key);
const leverPart=o=>brakeControl(o)&&/^BC(Shaft|ShaftSeal|Retainer|Welch|Seat|SpringLever|Lever|Stop|Pusher|Fork|Bolt|KL)[LR]$/.test(o.key);
const bleedPart=o=>brakeControl(o)&&/^BC(Bleed|Dust)/.test(o.key);
const adjustPart=o=>brakeControl(o)&&!leverPart(o)&&!bleedPart(o)&&!o.key.startsWith('BCInside');
const caliper=o=>o.group==='Rear caliper trial';
const caliperSet=o=>caliper(o)||rearBrake(o);
const rearBrake=o=>o.group==='Rear brake hardware';
const padCorner=o=>rearBrake(o)||/^(RearDisc|WESeat)[LR]$/.test(o.key);
const outerPart=o=>o.group==='Outer mount fit';
const crownFit=o=>o.group==='Rear crown fit';
const rearModule=o=>outerPart(o)||wheelEnd(o)||crownFit(o)||/^Fit(R1[234]|U15)[LR]$/.test(o.key)||
 (pivotAssembly(o)&&o.key!=='JigR07R'&&!/^(TALink|JigR08)/.test(o.key));
const rearCar=o=>rearModule(o)||(assembled(o)&&!/^(TubR06|R0[78]|R1[234]|U1[45])[LR]$/.test(o.key));
const outerStack=o=>outerPart(o)&&o.key!=='OCInnerR'||/^(JigShim|TAPlate)[LR]$/.test(o.key);
const pivotFitPart=o=>o.group==='Rear pivot fit';
const pivotAssembly=o=>pivotFitPart(o)||mountStudy(o)||(trailingPart(o)&&!o.key.startsWith('TAEnd'));
const armViews=['arms','armleft','armbox','armpivot','armend','armbracket','armfit','armrail'];
const trailingPart=o=>['Arm structure','Arm pivot','Arm mounts'].includes(o.group);
const armPivot=o=>o.group==='Arm pivot'&&o.key.endsWith('R');
const armMount=o=>o.group==='Arm mounts'&&o.key.endsWith('R');
const endViews=['wheelends','endright','endplate','endbolt','endstack','enddisc'];
const wheelEnd=o=>['Bearing carriers','Bearing retainers','Bearing hardware'].includes(o.group);
const endStack=o=>(wheelEnd(o)||rearHub(o))&&o.key.endsWith('L');
const kitViews=['shimkit','camshims','cambolt','camplug'];
const kitPart=o=>['Camber shims','Trailing arm fasteners'].includes(o.group);
const strutViews=['strut','struthead','strutseat','strutbearing'];
const supportViews=['service','supportdrive','powerfix','enginebar','gearfix','gearinsert','barsolo'];
const detailGroups=['Engine bar details','Transmission hanger details'];
const supportNew=o=>detailGroups.includes(o.group);
const engineSupport=o=>o.group===detailGroups[0]||supportSet.engine.includes(o.key);
const gearSupport=o=>o.group===detailGroups[1]||supportSet.gearbox.includes(o.key);
const lateSupport=o=>engineSupport(o)||gearSupport(o);
const revisedDrive=o=>supportNew(o)||(tubFit(o)&&!supportSet.omitted.includes(o.key));
const rearGroups=['Side shift linkage','Rear fuel pump','Heater valves and ducts','Heater controls','Service apertures'];
const retroViews=['service','servicedrive','shiftrod','rearflow','flappers','heating','pumpfit','servicelayout'];
const rearService=o=>rearGroups.includes(o.group);
const retired=new Set(['SelectorRod','TubC03','TubC05','R10R']);
const serviceDrive=o=>rearService(o)||(revisedDrive(o)&&!retired.has(o.key));
const exhaustGroups=['Heat exchanger L','Heat exchanger R','GA muffler','Exhaust joints','Filter and return branch'];
const exhaustViews=['service','exhaustdrive','gaexhaust','leftheat','rightheat','primaries','muffler','exhaustfit','fuelrear','filteronly'];
const exhaustParts=o=>exhaustGroups.includes(o.group);
const tunnelFuel=o=>['TunnelFeed','TunnelReturn','SleeveFeed','SleeveReturn'].includes(o.key);
const hotSide=o=>exhaustParts(o)&&o.group!==exhaustGroups[4];
const exhaustDrive=o=>serviceDrive(o)||exhaustParts(o)||tunnelFuel(o);
const connectionGroups=['Rear fuel plumbing','Auxiliary heater blower','Socket trial','Hanger trial'];
const connectionViews=['service','connections','blower','fuelplumbing','hanger','hangerfit','shifttravel','shiftoriginal'];
const connectedDrive=o=>!['PumpShelf','LinkCup','TunnelReturn'].includes(o.key)&&(exhaustDrive(o)||connectionGroups.slice(0,3).includes(o.group));
const shiftStudy=()=>['shifttravel','shiftoriginal'].includes(G.value);
const linkage=(o,cup)=>o.key===cup||o.key!=='LinkCup'&&Object.hasOwn(shiftMotion.groups,o.key)||['LinkRing','SupportBar','ShiftConsole','HXUpperL','HXLowerL'].includes(o.key);
const hangerGroups=['GA end cover','GA hanger and mounts',...exhaustGroups.slice(0,4).map(g=>'Registered '+g)];
const fittingGroups=['Pump strap fittings','Fuel hose clips'];
const hangerViews=['service','hangerdrive','gahanger','coverposts','newexhaust','jointpair','pumpmount','clipdetail','pumpclips','rearplumbing'];
const hardwareView=()=>['pumpmount','clipdetail','pumpclips','rearplumbing'].includes(G.value);
const earlierRear=new Set([...hungexhaustOriginals,...pumphardwareOriginals]);
const hungPart=o=>hangerGroups.includes(o.group);
const fitting=o=>fittingGroups.includes(o.group);
const newExhaust=o=>!earlierRear.has(o.key)&&(hotSide(o)||hungPart(o)&&o.key!=='HungCover');
const rearFuel=o=>!earlierRear.has(o.key)&&(fitting(o)||[connectionGroups[0],exhaustGroups[4],rearGroups[1]].includes(o.group));
const hangerDrive=o=>!earlierRear.has(o.key)&&(connectedDrive(o)||hungPart(o)||fitting(o));
const flowGroups=['Heater supply','Air path L','Air path R'];
const flowPart=o=>flowGroups.includes(o.group);
const oldFlow=new Set(['GAAirInlet','GAAirOutlet','HXFrontL','HXFrontR','AuxPipeL','AuxPipeR']);
const earlierGas=new Set(fuelPose.removed);
const assembled=o=>!earlierGas.has(o.key)&&(djetInstalled(o)||flowPart(o)||(!oldFlow.has(o.key)&&(o.key==='DashStrip'||hangerDrive(o)||(o.base&&!earlierRear.has(o.key)&&!['PumpShelf','LinkCup','TunnelReturn'].includes(o.key)&&!retired.has(o.key)&&!cabinOmit.has(o.key)&&!supportSet.omitted.includes(o.key)))));
const tubViews=['tubfit','tubcar','tubpan','tubseat','tubports','tubsides','tubparts'];
const tubStudy=o=>o.group.startsWith('Cabin fit ');
const tubBody=o=>tubStudy(o)||['RegUpper','C11','C12','C07L','C07R','C10L','C10R'].includes(o.key);
const tubFit=o=>cabinKeys.has(o.key);
const datumViews=['mounted','datums','mountcompare','casepads','datumbody','datumwall'];
const registered=o=>o.group.startsWith('Registered ')&&!hungPart(o);
const mounted=o=>registered(o)||rearMount(o)||airPart(o)||['R02','R05'].includes(o.key)||
 ((drivePart(o)||gaPart(o))&&!['GACaseL','GACaseR','TailCase'].includes(o.key));
const trialView=()=>['mountcompare','mountfit','wallfit','tailfit','tailfloor'].includes(G.value);
const gearbox=o=>['Transaxle','Gearbox outputs'].includes(o.group);
const rearHub=o=>['Rear hubs','Rear wheel bearings'].includes(o.group);
const driver=o=>o.group==='Seats'&&o.key.endsWith('L');
const cabinPart=o=>o.evidence==='cad/cabin/README.md';
const controlsPart=o=>o.evidence==='cad/controls/README.md';
const footControls=o=>['Pedal cluster','Footboards'].includes(o.group);
const tracks=o=>o.group==='Seat runners'||o.key==='C04'||/^C1[3-7][LR][IO]$/.test(o.key);
const tunnelSet=o=>o.group==='Gearshift'||['C03','C11','C12'].includes(o.key);
const dashboard=o=>o.key==='DashStrip'||(cabinPart(o)&&o.group!=='Door furniture');
const dashGlass=o=>dashboard(o)||['G01','G02','U01','U03','U04','G03L','G03R','G04','G05L','G05R','G06'].includes(o.key);
const inletGroups=['GA inlet L','GA inlet R','GA air distributor'];
const runnerPart=o=>inletGroups.includes(o.group), throttlePart=o=>o.group==='GA throttle';
const flowViews=['flowfit','heaterflow'], inletViews=['intakefit','induction','retainer','throttle'];
const flowRefs=new Set(['SupportBar','HXElbowL','HXElbowR','LinkRod','AuxHose','AuxCap']);
const jetGroup='GA injectors', regulatorGroup='D-Jet pressure regulator';
const jet=o=>o.group===jetGroup, regulator=o=>o.group===regulatorGroup;
const heatGuide=o=>['Heater branch L','Heater branch R'].includes(o.group);
const guideRefs=new Set(['GAAirInlet','GAAirOutlet','SupportBar','HXFrontL','HXFrontR','HXElbowL','HXElbowR','AuxPipeL','AuxPipeR']);
const loopGroups=['D-Jet delivery','GA injector feeds','D-Jet return'];
const controlGroups=['GA cold start','GA idle bypass','GA throttle linkage'];
const fuelStudy=o=>loopGroups.includes(o.group), airBox=o=>o.group==='GA air cleaner', airControl=o=>controlGroups.includes(o.group);
const inductionSet=o=>runnerPart(o)||throttlePart(o)||jet(o)||regulator(o)||fuelStudy(o);
const djetInstalled=o=>airBox(o)||airControl(o)||(inductionSet(o)&&o.key!=='InPlenum');
const engineHeads=o=>o.key==='GAHeadL'||o.key==='GAHeadR';
const loopViews=['loopfit','fuelloop','fuelpath'];
const airStudies=['breathing','airbox','coldstart','idleair','linkage'];
const sparkGroups=['GA distributor','GA ignition coil','GA ignition leads','GA pressure sensor','GA deceleration valve','GA vacuum connections'];
const sparkGroupsView=['distributor','igncoil','plugleads','mps','decel','vacuum'];
const sparkViews={ignition:'Ignition',distributor:'Ignition',igncoil:'Ignition',plugleads:'PlugLeads',mps:'VacuumUnits',decel:'VacuumUnits',vacuum:'VacuumLines',sparkfit:'VacuumLines'};
const sparkContext=new Set('GAHeadL GAHeadR GATinL GATinR GAFlapGuide GasBridge GasReturn InRunnerL InRunnerR BoxPan BoxCover'.split(' '));
const sparkPart=o=>sparkGroups.includes(o.group);
const sparkNative=key=>['ignition','vacuum','sparkfit'].includes(key)?'SparkFit':sparkViews[key];
const seatingGroups=['GA plug seating','GA spark plugs','GA inclined leads'];
const ventGroups=['GA breather box','GA oil filler','GA crankcase valve'];
const emissionGroups=['GA carbon canister','GA flashback arrestor'];
const plugOmitted=new Set(['GAHeadL','GAHeadR','GATinL','GATinR','GasReturn']);
const plugReview=o=>seatingGroups.includes(o.group)||((sparkPart(o)||sparkContext.has(o.key))&&!plugOmitted.has(o.key)&&!/^HT(Plug|Cable|Seal)[1-4]$/.test(o.key));
const fillerParts=o=>ventGroups.includes(o.group);
const bankGroups=['GA bank crank','GA bank case','GA bank heads','GA bank intake','GA bank exhaust','GA bank cylinders'];
const bankStudy=o=>bankGroups.includes(o.group)||Object.hasOwn(bankOffsets,o.key);
const bankServiceGroups=['GA bank tin','GA bank heater','GA bank pushrods','GA bank fuel','GA bank signal','GA bank leads'];
const formedGroups=['GA stamped covers','GA forged rockers','GA rocker box heads'];
const formed=o=>formedGroups.includes(o.group);
const boxEngine=o=>formed(o)||o.key==='GACycleCam'||(withServices(o)&&!/^GA(Cam$|OffsetHead|PathLever|Cover|Cork|Bail)/.test(o.key));
const oldBoxCar=new Set([...priorBankParts,'GAStatWire','GAStatWheel','GAStatBolt','GAStatSeal']);
const cableTrial=o=>o.group==='GA cable trial';
const boxCar=o=>boxEngine(o)||cableTrial(o)||(assembled(o)&&!withServices(o)&&!oldBoxCar.has(o.key));
const portParts=o=>o.group==='GA service bores';
const trialShaft=o=>o.group==='GA shaft fixture';
const replacePorts=o=>/^GA(FormHead|Guide)/.test(o.key);
const portEngine=o=>portParts(o)||(boxEngine(o)&&!replacePorts(o));
const portCar=o=>portParts(o)||(boxCar(o)&&!replacePorts(o));
const pullStations=[0,65,75];
const slopeGroups=['GA inclined case','GA inclined pushrods','GA inclined heads','GA inclined valves'];
const thermalPart=o=>o.group==='GA heat exchanger trial';
const thermalKit=o=>thermalPart(o)||thermalFixed.includes(o.key)||(pivotKit(o)&&!o.key.startsWith('GAPivotHead'));
const heaterSide=(o,h)=>o.key.endsWith(h)&&(thermalPart(o)||thermalFixed.includes(o.key)||/^GA(PivotBail|RailCover|RailCork)/.test(o.key));
const heatHand=()=>G.value==='bailright'?'R':G.value==='bailleft'?'L':'';
const hxTag=()=>G.value.startsWith('tubehx')?G.value.slice(6).toUpperCase():'';
const hxMoves=()=>thermalPulls[hxTag()];
const hxViews=Object.keys(thermalPulls).map(k=>'tubehx'+k.toLowerCase());
const heatRelease=()=>thermalBails[heatHand()].map(p=>({...p,hits:p.hits.length?[...p.hits,'GAPivotBail'+heatHand()]:[]}));
const rightBails=Object.fromEntries(Object.entries(pivotMeshes).map(([key,m])=>[key,
 {...m,turnHalf:true,lo:[3116-m.lo[0]-m.span[0],-m.lo[1]-m.span[1],m.lo[2]]}]));
const flexShapes=()=>heatHand()==='R'?rightBails:pivotMeshes;
const accessKey=()=>G.value.startsWith('access')?G.value.slice(6).toUpperCase():'';
const flexView=()=>!!heatHand()||['pivotflex','pivotheat'].includes(G.value);
const pivotKit=o=>o.group==='GA pivot study'||(clipKit(o)&&!/^GA(ClipBail|RailHead)/.test(o.key));
const pivotCover=o=>/^GA(Pivot(Head|Bail)|Rail(Cork|Cover))L$/.test(o.key);
const accessIds=Object.keys(accessTrials).map(tag=>'access'+tag.toLowerCase());
const accessPart=(o,tag)=>o.key==='GAPivotHead'+tag[2]||o.key==='GASlopeCase'+tag[2]||
 (o.key.endsWith(tag)&&/^GASlope(Tube|SealInner|SealOuter)/.test(o.key))||
 (o.key.endsWith(tag[2])&&/^HX(Ear[AB]|Elbow)/.test(o.key));
const flexFrames=heated=>pivotPoses.map(p=>{
 const hits=heated?Object.keys(p.service_mm3).filter(k=>p.service_mm3[k]>.001):[];
 if(hits.length)hits.push('GAPivotBailL');
 return {...p,hits};
});
const clipViews=['clipfit','cliphead','clipwire','clipcover','clipbail','clippull','clipsection'];
const clipPart=o=>o.key.startsWith('GAClip');
const clipKit=o=>clipPart(o)||(railKit(o)&&!o.key.startsWith('GABenchBlock'));
const clipAccess=()=>['clippull','clipsection'].includes(G.value);
const railViews=['railfit','railhead','railbox','railcycle','railarm','railpull'];
const railPart=o=>o.key.startsWith('GARail');
const railKit=o=>railPart(o)||((linked(o)||slopeKit(o))&&!/^GA(SlopeHead|Form|LinkArm)/.test(o.key));
const linkViews=['linkfit','linkhead','linkcycle','linkarms','linkpull'];
const linked=o=>o.group==='GA inclined rockers';
const rockerMotion=()=>['cliphead','clipwire','railhead','railcycle','linkcycle','linkhead'].includes(G.value);
const slopeViews=['thermalfit','pivotfit',...clipViews,...railViews,...linkViews,'slopefit','slopehead','slopecycle','slopegear','slopecase','slopepull'];
const slopeKit=o=>slopeGroups.includes(o.group)||['GA head hardware','GA slotted cylinders'].includes(o.group)||trialShaft(o)||/^GAForm(Cover|Cork)/.test(o.key);
const slopeAngle=slopeData.angle_deg*Math.PI/180;
const gridGroups=['GA case grid','GA slotted cylinders','GA head grid','GA head hardware'];
const gridViews=['gridfit','gridcore','griddeck','gridfix','gridmount','gridlimit','gridpull'];
const gridFrame=o=>gridGroups.includes(o.group)||trialShaft(o)||/^GA(PortGuide|Path(Tube|Seal))/.test(o.key);
const pulling=()=>!!hxMoves()||flexView()||accessIds.includes(G.value)||['portpull','gridpull','slopepull','linkpull','railpull','clippull','clipsection','clipbail'].includes(G.value);
const gridStops=Object.keys(gridPull.EAR.poses_mm3).filter(d=>Object.values(gridPull).every(r=>d in r.poses_mm3)).map(Number).sort((a,b)=>a-b);
function pullContacts(mm){
 const hits=new Set();
 for(const [key,row] of Object.entries(gridPull)){
  if(!key.endsWith('R'))continue;
  for(const pair of Object.keys(row.poses_mm3[mm]))for(const part of pair.split(' '))hits.add(part);
 }
 return hits;
}
const boxViews=['portcar','portfit','porthead','portpull','portguides','shaftbench','shaftclash','boxcar','boxfit','boxseat','boxstroke','boxarms','boxpress'];
const cycleViews=['cliphead','clipwire','railhead','railcycle','linkhead','linkcycle','slopecycle','portfit','boxfit','boxstroke','valvecycle','valveone','camphase','covertravel'];
const cycleSet=new Set(cycleKeys);
const bankServiceViews=[...boxViews,...cycleViews,'bankservice','revisedtin','bankheater','bankvalves','bankrod','bankwires','bankfuel'];
const withServices=o=>bankStudy(o)||bankServiceGroups.includes(o.group)||Object.hasOwn(serviceOffsets,o.key);
const serviceFocus={
 revisedtin:/^(GAPathTin|GAFlap|GAOffsetHead|InRunner|InFlange|FireEnd|FireSeal|DistBody)/,
 bankheater:/^(GAPathBranch|GAPathPipe|Flow|HXElbow|GAOffsetHXUpper|SupportBar|LinkRod|GAOffsetHeadL)/,
 bankvalves:/^GA(Path(Push|Tube|Seal|Lever)|Tappet|Cam|Rocker|Spread|SideWasher|BearingBlock|Adjust|Locknut|Valve|Insert|Guide|Spring|Retainer|Lock[12])/,
 bankrod:/^(GAPath(Push|Tube|SealInner|SealOuter|Lever)EAR|GATappetEAR|GAAdjustEAR|GALocknutEAR|GARockerShaftAR)$/,
 bankwires:/^(GAPath(Wire|Tin)|Dist|HT|Spark|Fire)/,
 bankfuel:/^(GAPath(Gas|Signal)|Gas|Jet|In|DReg|GASeatReturn|GAOffsetBox|AuxGAValve|Map)/
};
const servicePart=key=>o=>withServices(o)&&serviceFocus[key].test(o.key);
const bankServiceGuide='ga-bank-cooling-and-services';
const bankViews=[...bankServiceViews,'bankfit','banklayout','bankcrank','bankinlet','bankout','bankbarrel'];
const bankGuide='ga-cylinder-bank-registration';
const breatherGroups=['GA forward breather','GA fan-end crankcase','GA linked breather','GA plenum trial','GA forward idle air'];
const breatherExtras=new Set(('AuxGAHookA AuxGAHookF AuxGAPin AuxGAPlug AuxGASpring AuxGAStand AuxGAStop AuxGAValve AuxGAWire '+
 'BoxBand1 BoxBand2 BoxBoot BoxClipAI BoxClipAO BoxClipFI BoxClipFO BoxPaper BoxSeal FlowHousing FlowReturn GAAirLid GAFlapRod GasStart '+
 'InBootAL InBootAR InBootFL InBootFR TBCoil TBDisc TBLever TBScrewL TBScrewR TBSeal TBSpindle TBSwitch').split(' '));
const breatherFit=o=>breatherGroups.includes(o.group)||breatherExtras.has(o.key)||(plugReview(o)&&!['VacPlenum','VacLine10'].includes(o.key));
const serviceStudies={
 ...Object.fromEntries(['koni','konifront','konirear'].map(k=>[k,['Koni','Koni','koni-dampers']])),
 ...Object.fromEntries(['brakecircuit','proportioning','banjo','frontlines','rearlines','tunnelpipe','fronthose','frontbrakehoser','rearhose','rearbrakehoser','brakeunion','hoseend'].map(k=>[k,['BrakeCircuit','BrakeCircuit','brake-circuit']])),
 ...Object.fromEntries(['brakesupply','brakemaster','warningcontact','pushrod','brakejar','fillerbasket','jarstrap','brakefeed','inletseats'].map(k=>[k,['BrakeHydraulics','BrakeHydraulics','brake-hydraulics']])),
 ...Object.fromEntries(['handrelease','ratchet','pushbutton'].map(k=>[k,['HandRelease','HandRelease','rear-brake-installation']])),
 ...Object.fromEntries(['parkcables','parkyoke','parkfork','parkboots'].map(k=>[k,['ParkingCables','ParkingCables','rear-brake-installation']])),
 ...Object.fromEntries(['brakefit','brakeleft','brakemodule','fittedcar','parkbrake','adjusters','bleeders','newcal','shields','steelrear'].map(k=>[k,
   ['BrakeCorner',k==='shields'?'BrakeShields':k==='steelrear'?'RimTrial':'BrakeControls','rear-brake-installation']])),
 ...Object.fromEntries(['rearcaliper','calleft','calbody','calpiston','calbore','caldisc','calrim'].map(k=>[k,
   ['RearCalipers','RearCalipers','rear-caliper-trial']])),
 ...Object.fromEntries(['rearbrakes','padface','padleft','padpins','padcompare','padright','paddisc','brakecar'].map(k=>[k,
   ['RearBrakes','RearBrakes','rear-brake-hardware']])),
 ...Object.fromEntries(['rearcar','rearmodule','outerstack','outerleft','outerbolt','pumpclear'].map(k=>[k,
   ['RearModule','OuterMounts','outer-mount-fit']])),
 ...Object.fromEntries(['axlepivots','axlepivotleft','axleinner','axleouter','pivotthreads'].map(k=>[k,
   ['PivotAssembly','AxlePivots','rear-pivot-fit']])),
 ...Object.fromEntries(['thermalfit','heatpair','heatjoint','heaterduct','bailleft','bailright',...hxViews].map(k=>[k,
  ['ThermalFit',['heatpair','heaterduct','bailleft','bailright'].includes(k)?'HeatShell':'PortJoints','ga-exhaust-joints']])),
 heatcut:['PortSection','PortSection','ga-exhaust-joints'],
 pivotfit:['PivotFit','PivotBox','ga-service-access'],
 pivotflex:['PivotFit','PivotBox','ga-service-access'],
 pivotheat:['PivotFit','PivotBox','ga-service-access'],
 accessfit:['TubeAccess','PivotBox','ga-service-access'],
 ...Object.fromEntries(accessIds.map(id=>[id,['TubeAccess','InclinedTubes','ga-service-access']])),
 clipfit:['ClipFit','ClipSet','ga-retaining-wires'],
 cliphead:['ClipFit','ClipSet','ga-retaining-wires'],
 clipwire:['ClipFit','ClipSet','ga-retaining-wires'],
 clipcover:['ClipFit','ClipSet','ga-retaining-wires'],
 clipbail:['ClipFit','ClipSet','ga-retaining-wires'],
 clippull:['ClipFit','InclinedTubes','ga-retaining-wires'],
 clipsection:['TubeSection','TubeSection','ga-retaining-wires'],
 railfit:['RailFit','RailBox','ga-rocker-housing'],
 railhead:['RailFit','RailBox','ga-rocker-housing'],
 railcycle:['RailFit','RailArms','ga-rocker-housing'],
 railarm:['RailArms','RailArms','ga-rocker-housing'],
 railbox:['RailBox','RailBox','ga-rocker-housing'],
 railpull:['RailFit','InclinedTubes','ga-rocker-housing'],
 linkfit:['LinkFit','LinkGear','ga-rocker-linkage'],
 linkhead:['LinkFit','LinkGear','ga-rocker-linkage'],
 linkcycle:['LinkFit','LinkGear','ga-rocker-linkage'],
 linkarms:['LinkGear','LinkGear','ga-rocker-linkage'],
 linkpull:['LinkFit','InclinedTubes','ga-rocker-linkage'],
 slopefit:['InclinedFit','InclinedHeads','ga-inclined-valves'],
 slopehead:['InclinedFit','InclinedHeads','ga-inclined-valves'],
 slopecycle:['InclinedFit','InclinedGear','ga-inclined-valves'],
 slopegear:['InclinedGear','InclinedGear','ga-inclined-valves'],
 slopecase:['InclinedCase','InclinedCase','ga-inclined-valves'],
 slopepull:['InclinedFit','InclinedTubes','ga-inclined-valves'],
 gridfit:['GridFit','GridHeads','ga-head-stud-grid'],
 gridcore:['GridCase','GridCase','ga-head-stud-grid'],
 griddeck:['GridBarrels','GridBarrels','ga-head-stud-grid'],
 gridfix:['HeadFix','HeadFix','ga-head-stud-grid'],
 gridmount:['GridFit','GridHeads','ga-head-stud-grid'],
 gridlimit:['GridFit','ShaftBench','ga-head-stud-grid'],
 gridpull:['GridFit','HeadFix','ga-head-stud-grid'],
 portcar:['PortFit','PortHeads','ga-head-passages'],
 portfit:['PortFit','PortHeads','ga-head-passages'],
 porthead:['PortHeads','PortHeads','ga-head-passages'],
 portpull:['PortFit','PortHeads','ga-head-passages'],
 portguides:['PortHeads','PortHeads','ga-head-passages'],
 shaftbench:['ShaftBench','ShaftBench','ga-head-passages'],
 shaftclash:['ShaftBench','ShaftBench','ga-head-passages'],
 boxcar:['BoxDrive','BoxCable','ga-stamped-rocker-boxes'],
 boxfit:['BoxFit','PressedBox','ga-stamped-rocker-boxes'],
 boxseat:['BoxFit','RimHeads','ga-stamped-rocker-boxes'],
 boxstroke:['BoxFit','CupArms','ga-stamped-rocker-boxes'],
 boxarms:['CupArms','CupArms','ga-stamped-rocker-boxes'],
 boxpress:['PressedBox','PressedBox','ga-stamped-rocker-boxes'],
 covertravel:['CycleCover','CycleCam','ga-valve-motion'],
 valvecycle:['ValveCycle','CycleCam','ga-valve-motion'],valveone:['ValveCycle','CycleCam','ga-valve-motion'],camphase:['ValveCycle','CycleCam','ga-valve-motion'],
 bankservice:['BankService','BankCooling',bankServiceGuide],revisedtin:['BankService','BankCooling',bankServiceGuide],
 bankheater:['BankService','BankCooling',bankServiceGuide],bankvalves:['BankService','BankRods',bankServiceGuide],
 bankrod:['BankService','BankRods',bankServiceGuide],bankwires:['BankService','BankLeads',bankServiceGuide],
 bankfuel:['BankService','BankFuel',bankServiceGuide],
 bankfit:['BankFit','BankCore',bankGuide],banklayout:['BankFit','BankHeads',bankGuide],
 bankcrank:['BankFit','BankCore',bankGuide],bankinlet:['BankFit','BankIntake',bankGuide],
 bankout:['BankFit','BankExhaust',bankGuide],bankbarrel:['BankCylinders','BankCylinders',bankGuide],
 breatherfit:['BreatherFit','BreatherIntake','ga-breather-and-intake-fit'],towercase:['BreatherPad','BreatherPad','ga-breather-and-intake-fit'],
 oilpath:['BreatherFit','BreatherPad','ga-breather-and-intake-fit'],freshplenum:['BreatherIntake','BreatherIntake','ga-breather-and-intake-fit'],
 revisedair:['BreatherFit','BreatherIntake','ga-breather-and-intake-fit'],
 plugreview:['PlugReview','PlugSeats','ga-inclined-spark-plugs'],plugtin:['PlugSeats','PlugSeats','ga-inclined-spark-plugs'],
 sparkplug:['SparkPlugs','SparkPlugs','ga-inclined-spark-plugs'],plugbank:['PlugReview','SparkPlugs','ga-inclined-spark-plugs'],
 oilfiller:['OilFiller','OilFiller','ga-oil-filler-and-breather'],fillerfit:['FillerFit','OilFiller','ga-oil-filler-and-breather'],
 pcv:['OilFiller','OilFiller','ga-oil-filler-and-breather'],canister:['VaporControl','VaporControl','ga-ventilation-hoses'],
 flashback:['VaporControl','VaporControl','ga-ventilation-hoses'],vaporlines:['VaporControl','VaporControl','ga-ventilation-hoses']
};
const jetViews=['injection','injectors','injector','fuelreg'];
const guideViews=['branches','guideleft','guideright','branchfit'];
const railGroup='D-Jet fuel distributors';
const dashViews=['dashglass','dashback','dashstrip'];
const doorSet=(o,side)=>o.key.endsWith(side)&&(o.group==='Door furniture'||/^G3[34]/.test(o.key));
const driverControls=new Set('MainShaft ColumnTube ColumnRace ColumnClip1 ColumnClip2 Guide SwitchShell SignalLever WiperLever Handwheel WheelNut HornPad'.split(' '));
const dialLens=o=>/^(Speed|Tach|Combi)Lens$/.test(o.key);
// Printed legends are display finishes. Their positions use millimetres on the
// dial or fascia so they stay registered when the assembly is exploded.
const prints=new Map();
function cabinPrints(gl,prints){
 function print(key,width,height,paint){
   const canvas=document.createElement('canvas');canvas.width=1024;canvas.height=512;
   const ctx=canvas.getContext('2d');ctx.scale(canvas.width/width,canvas.height/height);
   ctx.translate(width/2,height/2);ctx.fillStyle='#f0eee3';ctx.textAlign='center';ctx.textBaseline='middle';
   function label(text,x,z,size){ctx.font='bold '+size+'px Arial';ctx.fillText(text,x,-z)}
   paint(ctx,label);
   const tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);
   gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,canvas);
   gl.generateMipmap(gl.TEXTURE_2D);
   prints.set(key,tx);
 }
 function dial(label,n,step,start,sweep,rad,size){
   for(let i=1;i<=n;i++){
     const a=(start-sweep*i/n)*Math.PI/180;
     label(String(i*step),rad*Math.cos(a),rad*Math.sin(a),size)
   }
 }
 print('TachDial',112,112,(ctx,label)=>{
   dial(label,7,1,218,258,38,7.1);label('UPM/RPM',0,-22,3.5);label('x 1000',0,-26.5,3);
   label('VDO',0,-44,2.8);
 });
 print('SpeedDial',97,97,(ctx,label)=>{
   dial(label,5,30,204,234,31,6);label('MPH',0,-13,3.7);label('VDO',0,-36,2.5)
 });
 print('CombiDial',97,97,(ctx,label)=>{
   label('TEMP',0,33,3.4);label('TANK',0,-31,3.6);
   label('R     ½     1',0,-35,3.1);label('OIL',29,7,3.2);label('G',-30,7,3.3);
 });
 print('ClimateFace',181,48,(ctx,label)=>{
   label('FAN',-79,14,4.6);label('DEF',-79,-14,4.2);
   label('LIFT BOTH UPPER LEVERS LEFT · LOWER LEVER RIGHT',0,-1.5-5,3.1);
 });
 print('BeltLamp',59,13,(ctx,label)=>label('FASTEN SEAT BELT',0,0,5.2));
 print('HazardInsert',19.6,19.6,(ctx,label)=>label('△',0,0,13));
}
const movingUnit=o=>gaPart(o)||airPart(o)||gearbox(o)||o.group==='Clutch';
const views={
 service:['Complete car',assembled,'Choose Entire vehicle or a subassembly beside Explode. Reassemble resets the slider. Pick a part to inspect below. FreeCAD includes the GA induction and fuel system. STEP contains the fuel loop.'],
 koni:['Matched Koni dampers',koni,'PET specifies these front and rear replacements together. Maximum extension shown on the bench. Verify lengths against the PCG parts.'],
 konifront:['Front Koni inserts',byGroup('Koni front inserts'),'Pilot, gland, wiper, stop and adjustable stems. The 446–622 mm Sport comparison is provisional.'],
 konirear:['Rear Koni dampers',byGroup('Koni rear dampers'),'Lower eye, sleeve, split seat ring and dished spring support. The 335–545 mm Sport comparison is provisional.'],
 brakecircuit:['Brake lines · late 1974',pressureStudy,'Bench layout from chassis 47429 15752. Estimated routing and hose pose. Caliper connections are free ends.'],
 proportioning:['Rear pressure regulator',regulatorBody,'Three-port 914 355 065 01, external parts and mounting hardware. No pressure calibration or internal valve.'],
 banjo:['Master cylinder · front outlet',banjoSet,'Distribution eye, cross-drilled bolt, metal seals and two captive nuts. Explode to see the passages.'],
 frontlines:['Front brake distribution',o=>o.group==='Front distribution'||/^Front [LR] brake hose$/.test(o.group),'Front pipes, 340 mm nominal hoses and later caliper lines. Bend positions are provisional.'],
 rearlines:['Rear brake distribution',o=>regulatorBody(o)||o.group==='Rear distribution'||/^Rear [LR] brake hose$/.test(o.group),'Direct outlets, pipes, clips, 270 mm nominal hoses and handed caliper lines.'],
 tunnelpipe:['Tunnel brake line',o=>o.group==='Brake tunnel line','Follow the feed through the elbow and the 24 mm coupling to the late regulator inlet.'],
 fronthose:['Front left hose and pipe',o=>o.group==='Front L brake hose','340 mm nominal hose and caliper hard line. Spring clips and two swaged ends.'],
 frontbrakehoser:['Front right hose and pipe',o=>o.group==='Front R brake hose','340 mm nominal hose. The later caliper pipe has no number in this PET row.'],
 rearhose:['Rear left hose and pipe',o=>o.group==='Rear L brake hose','270 mm nominal hose and 914 355 621 01 return arch.'],
 rearbrakehoser:['Rear right hose and pipe',o=>o.group==='Rear R brake hose','270 mm nominal hose and 914 355 622 01 return arch.'],
 brakeunion:['Tube coupling and flare nuts',o=>['HPUnion','HPTunnelB','HPInletB'].includes(o.key),'24 mm coupling with two 11 mm AF flare nuts. Tubes hidden to expose the socket bores.'],
 hoseend:['Hose ferrule and retainer',o=>['HPRLEndB','HPRLCrimpB','HPRLClipB','HPRLArchA'].includes(o.key),'Separate crimp sleeve, grooved socket, formed spring and tube nut. Flexible core and tube hidden.'],
 brakesupply:['Brake hydraulics · supply assembly',o=>brakeMaster(o)||brakeTank(o)||feedTube(o),'1974 US 914-4. Bench layout with estimated tube bends. The reservoir position and pipe lengths still need measurements.'],
 brakemaster:['Brake master cylinder · 17.46 mm',brakeMaster,'ATE 010039 housing, single-pole contact and pedal linkage. Piston and seal internals remain open.'],
 warningcontact:['Brake warning contact · 1974',warningContact,'Single terminal, plunger, insulator, O-ring and protective boot. Explode to inspect.'],
 pushrod:['Brake pushrod · pedal connection',pushRod,'95.2 mm piston rod with spherical tip, M10 nut, stop washer, eye and bellows.'],
 brakejar:['Brake fluid reservoir',brakeTank,'Twin outlet tank with sloping floor, internal baffle, filler, retaining band and short hoses.'],
 fillerbasket:['Filler cap and strainer',filler,'Scalloped cap, sealing ring and perforated strainer. The basket openings approximate the mesh.'],
 jarstrap:['Brake reservoir · retaining strap',strapSet,'Formed strap, 4.2 mm spring nuts, washers and pointed screws. Mounting panel omitted.'],
 brakefeed:['Reservoir supply pipes',feedTube,'Two swept tubes with beaded ends and inclined pass-through grommets. Bend stations are estimates.'],
 inletseats:['Master cylinder inlet seats',o=>/^(HM(Plug|Seat)|HTInlet)[12]$/.test(o.key),'Sectioned inlet ends in the guide. Inspect the support washers and raised beads inside the matching plugs.'],
 handrelease:['Handbrake · release linkage',o=>releasePart(o)||o.group==='Parking brake'&&o.key!=='ParkRod','Bent release rod, pawl and push button stack with the late lever. CAD links cover the six release parts.'],
 ratchet:['Handbrake · pawl and sector',o=>['HRPawl','HRBolt','ParkSector'].includes(o.key),'Static pawl engagement study. Check the tooth angles, contact and pivot against an original lever.'],
 pushbutton:['Handbrake · button and spring',o=>['ParkButton','HRRing','HRCoil','HRWasher'].includes(o.key),'Compression spring and seats inside the handle. Free length, rate and preload are estimates.'],
 parkcables:['Parking brake cables · layout',parkingCable,'Straight inspection layout. Cable lengths use catalog values as assumed pin spans. Routing and spring anchors need measurement.'],
 parkyoke:['Parking brake · equalizer',o=>parkingCable(o)&&/^PK(Yoke|Tab|Link|Return|Eye|Pin|Lock)/.test(o.key),'Explode the folded yoke, pull pivot, spring, and cable eyes. The short pull is visible in the full cable layout.'],
 parkfork:['Parking brake · rear clevis',o=>/^PK(Tail|Boot|Fork|Bolt|Clip)R$/.test(o.key),'Rear sleeve, fork, grooved 6 mm pin and lock. See the lever view for engagement.'],
 parkboots:['Parking brake · cable ferrules',o=>/^PK(Ferrule|Nut1|Nut2|Bellows)[LR]$/.test(o.key),'Compare both forward ferrules, double nuts and flexible sleeves. Threads use envelope diameters.'],
 brakefit:['Rear brakes · right wheel fit',o=>completeEnd(o)&&o.key.endsWith('R'),'Crowned ET40 steel pressing and 72.5 mm disc. Select the translucent wheel to inspect its face. FreeCAD includes both corners. STEP covers the new controls.'],
 brakeleft:['Rear brakes · left wheel fit',o=>completeEnd(o)&&o.key.endsWith('L'),'Mirrored installation trial with the new shield, wheel and caliper mechanism. The cable run is outside this study.'],
 brakemodule:['Rear brakes · wheel removed',o=>completeEnd(o)&&!raisedWheel(o)&&o.key.endsWith('R'),'Inspect the rotor, shield mounts and brake hardware. Explode the parking lever and adjusters separately.'],
 fittedcar:['Complete car · rear brake installation',o=>completeEnd(o)||(rearCar(o)&&!/^(SportR|WESeat)[LR]$/.test(o.key)),'Revised rear wheels and shield carriers in the parked trial. FreeCAD covers the rear corners and STEP the brake controls. Physical fit is unverified.'],
 parkbrake:['Parking brake lever and shaft',o=>leverPart(o)&&o.key.endsWith('R'),'Cam flat, thrust button, shaft closure, spindle seal, stop pin, lever and return spring. Static pose only.'],
 adjusters:['Rear caliper adjusters',o=>adjustPart(o)&&o.key.endsWith('R'),'Offset pinion and inner scroll, spring cups and outer adjuster. Tooth count and gear profile are inferred. Threaded interfaces use envelopes.'],
 bleeders:['Dual rear bleeders',o=>bleedPart(o)&&o.key.endsWith('R'),'Two M7 × 1 bleeders and dust caps. The 33 mm overall length is a supplier comparison. The late PET rows have no separate part numbers.'],
 newcal:['Rear caliper with controls',o=>completeCal(o)&&o.key.endsWith('R'),'Two piston stacks, inner drive, lever and bleeders. The earlier caliper trial is retained separately for comparison.'],
 shields:['Rear dust shield and carrier',o=>shield(o)&&o.key.endsWith('R'),'Raised outer lip, twelve oblong pressings, three new carrier bosses, retaining bar and M8 hardware. Mount coordinates require physical confirmation.'],
 steelrear:['Rear steel wheel · crowned',o=>raisedWheel(o)&&o.key.endsWith('R'),'5½J × 15 ET40. Barrel and wheel face datum preserved. The crown is a photo-based fit trial.'],
 rearcaliper:['Rear caliper · right',o=>caliperSet(o)&&o.key.endsWith('R'),'914-4 late casting study with the preceding pad kit. Explode to inspect the piston cups and seals. The outer casting and piston foul the wheel. Downloads cover the calipers only.'],
 calleft:['Rear caliper · left',o=>caliperSet(o)&&o.key.endsWith('L'),'Mirrored trial. Inspect the mounting ears and open handbrake shaft bore. Internal adjusters, bleeders and levers are missing. Wheel clearance fails.'],
 calbody:['Split caliper castings',o=>/^RC(Body(In|Out)|Port(High|Low))R$/.test(o.key),'The two halves meet at the disc midplane. Joint seals, fixing holes and pin seats are estimates. Internal fluid passages are incomplete.'],
 calpiston:['Rear piston and seals',o=>/^RC(Piston|Boot|Ring|Seal)OutR$/.test(o.key),'33 × 30 mm replacement cup with a dust boot, split wire and bore seal. Estimated internal grooves. No pressure or preload test.'],
 calbore:['Rear caliper · inboard half',o=>caliper(o)&&o.key.endsWith('InR'),'Inspect the piston seat and open adjuster housing. The parent caliper number identifies internal parts without a separate catalog callout.'],
 caldisc:['Rear caliper and carrier',o=>(caliper(o)||padCorner(o))&&o.key.endsWith('R'),'The 76.2 mm mounting centers match the carrier. Placement is provisional. See the wheel interference view before using this geometry.'],
 calrim:['Rear caliper · wheel interference',o=>o.key==='SportRR'||(caliper(o)||padCorner(o))&&o.key.endsWith('R'),'Known overlap with the translucent wheel center on the 72.5 mm disc study. Select the wheel to see its surface. See the guide for sections and the 7 mm offset comparison.'],
 rearbrakes:['Rear brake pads · right',o=>rearBrake(o)&&o.key.endsWith('R'),'914-4 replacement study. Explode the grooved pads, two different pins, shaped clips and riveted cross spring. See Rear caliper for the separate casting trial.'],
 padface:['Grooved pad · friction face',o=>['RBPadOutR','RBPlateOutR'].includes(o.key),'AP30 outline with the trial 914-4 stepped-pin opening. Explode to see the friction block and its steel backing separately.'],
 padleft:['Rear brake pads · left',o=>rearBrake(o)&&o.key.endsWith('L'),'Eleven solids on the left. The larger pin position and pad openings are estimates. No physical fit test.'],
 padpins:['Pad pins and spring',o=>rearBrake(o)&&o.key.endsWith('R')&&!/^RB(Plate|Pad)/.test(o.key),'The bowed saddle sits on the backing plates. Its lower leaf bears against both retaining pins. Spring preload is unknown.'],
 padcompare:['Pad backing · hole comparison',o=>['RBPlateOutR','RBEqual'].includes(o.key),'AP30 equal holes and a trial keyed opening. The equal openings foul the modeled stepped pin. Hole sections are estimated.'],
 padright:['Rear brake and disc · right',o=>padCorner(o)&&o.key.endsWith('R'),'Carrier and disc shown for context. The pad station and pin lengths need verification with a caliper. Downloads cover the brake hardware and comparison plate.'],
 paddisc:['Rear brake and disc · left',o=>padCorner(o)&&o.key.endsWith('L'),'Left rear brake study with the 282 mm rotor and carrier. The rotor is shown at its parked position. Downloads cover the brake study only.'],
 brakecar:['Complete car · rear pad study',o=>rearBrake(o)||rearCar(o),'Adds four pads and their hardware to the rear suspension trial. Calipers remain separate due to wheel interference. FreeCAD and STEP cover the brake study only.'],
 rearcar:['Complete car · rear suspension trial',rearCar,'Static comparison with both arms, revised mounts, wheel carriers and rear structure. Verify the trial clearances on a car before use. FreeCAD contains the rear module and STEP the mount changes.'],
 ...Object.fromEntries(Object.entries(petTrays).map(([tray,[name,hint]])=>
  ['pet'+tray.toLowerCase(),['PET · '+name,o=>o.tray===tray,hint]])),
 gahanger:['GA muffler hanger',o=>hungPart(o)&&!/^Hung(HXPipe|SilencerPort)/.test(o.key),'1973–74 2.0 L. The inner studs are 488.95 mm apart at their inside edges. Confirm the cover spacing and 1.01 mm hook clearance on an original car.'],
 coverposts:['Cover bosses and hanger studs',o=>hungPart(o)&&hangerGroups.slice(0,2).includes(o.group),'Inspect the ribbed seats, M8 studs, washers and lock nuts. The 130 mm upper pitch is estimated from photos.'],
 newexhaust:['GA exhaust with hanger',newExhaust,'Four revised primaries, split jackets and a transverse muffler. The hanger plane is provisional. Explode the hanger separately to inspect both hooks.'],
 jointpair:['GA muffler inlet joints',o=>hungPart(o)&&/^(HungHX(Rear|Gasket)|HungSilencer|HungJoint|HungBrace)/.test(o.key),'Check the flange stacks and four offset inlet tubes. The closest modelled tube gap is 2.20 mm.'],
 rearplumbing:['Rear plumbing with clips',rearFuel,'Four S12/9 clips with provisional stations. Rails and regulator are on the separate D-Jet bench.'],
 pumpmount:['Pump bands and isolators',o=>o.group===fittingGroups[0]||o.group===rearGroups[1]&&!earlierRear.has(o.key),'Each strap has an M5 screw and square nut in this trial. Check the hardware count and lower stud length against a two-strap installation.'],
 pumpclips:['Fuel pump hose clips',o=>o.group==='Fuel hose clips'&&/^Clip[DR](Band|Screw|Plate)$/.test(o.key)||['FuelRearDelivery','FuelRearBypass','PumpPortD','PumpPortR'].includes(o.key),'Delivery and return connections. The clamp ear directions are provisional.'],
 clipdetail:['S12/9 fuel hose clamp',o=>o.group==='Fuel hose clips'&&o.key.startsWith('ClipD'),'9 mm band on a 12 mm hose, with a slotted screw and retaining plate. Screw and ear dimensions are estimated.'],
 dashglass:['Through the windshield',dashGlass,'Exterior view of the closed instrument hood. Hide the pad to reveal the three gauge cases.'],
 dashback:['Instrument hood from outside',dashboard,'Same direction with the glass and cowl removed. Rotate to inspect the driver side.'],
 dashstrip:['Lower windshield strip',o=>o.key==='DashStrip','Two legs follow the turned flange under the windshield. Free profile and compression need measurements.'],
 heatcut:['Exhaust port · section',o=>o.group==='GA exhaust sections','Section through the right front exhaust joint. Explode to inspect the copper ring, oval neck and drilled stud sleeves. The sealing land has incomplete support.'],
 heatjoint:['Exhaust port · flange and ring',o=>/^GATherm(EarAR|SealAR)$/.test(o.key),'The 43 × 37 × 2 mm copper ring sits 25 mm above the sleeve faces. Select the section view to see the mating pipe and head.'],
 heatpair:['Heat exchangers · pressed jackets',o=>/^GATherm(?!Head)/.test(o.key)||/^(FlowPlate|HXEnd|HungHXRear)[LR]$/.test(o.key),'Explode both jackets to see the paired primaries, formed center valleys, seam returns, oval port joints and stepped elbows. STEP contains the shells and elbows.'],
 heaterduct:['Heater elbows · sockets',o=>/^(GAThermElbow|HeatBox|FlowPlate)[LR]$/.test(o.key),'Each elbow has a flapper spigot, standing seam and reduced end with two screw holes. The bends interpolate the existing end stations.'],
 thermalfit:['GA heads · revised heat exchangers',thermalKit,'258-part static trial including both upper tins, flapper housings and exhaust joints. Tube extraction, bail travel and sealing support remain unresolved.'],
 bailleft:['Bail and revised heater · left',o=>heaterSide(o,'L'),'Rotate the wire to see sampled interference in red. The first left contact is with the elbow at 26°. The motion is prescribed, with no load test.'],
 bailright:['Bail and revised heater · right',o=>heaterSide(o,'R'),'The right wire first intersects the upper jacket at the 60° sample. Red indicates solid overlap with the moving wire.'],
 ...Object.fromEntries(Object.keys(thermalPulls).map(tag=>{
   const side=tag[2],front=(tag[1]==='A')===(side==='R');
   const title=(side==='R'?'Right ':'Left ')+(front?'front ':'rear ')+(tag[0]==='I'?'inlet':'exhaust')+' · revised joint';
   const shown=o=>o.key==='GAThermHead'+side||o.key==='GASlopeCase'+side||
    (o.key.endsWith(tag)&&/^GASlope(Tube|SealInner|SealOuter)/.test(o.key))||
    (o.key.endsWith(side)&&/^GATherm(Ear[AB]|Seal[AB]|Elbow)/.test(o.key));
   return ['tubehx'+tag.toLowerCase(),[title,shown,'Same withdrawal path with new port hardware. Red marks sampled contact. The complete fixture was used for checks. Only the receivers, seals, elbow and stud sleeves are displayed here.']];
 })),
 pivotflex:['Bail flex · bench',pivotCover,'Move the slider to inspect 20 trial shapes. Both pins slide in the revised bosses. The rise is imposed. Wire stiffness, preload and clearance between poses remain unverified.'],
 pivotheat:['Bail flex · heater fitted',o=>pivotCover(o)||(o.key.endsWith('L')&&accessContext.includes(o.key)),'Red marks measured wire overlap with the left heater hardware. The inlet elbow already intersects the wire at rest. The downloads contain the seated head trial.'],
 pivotfit:['GA heads · revised pivots',pivotKit,'224 parts with the hinge bosses at the height of the two stamped grooves. Explode for inspection. The revised axis is an estimate.'],
 accessfit:['Tube access · tin and exhaust',o=>accessContext.includes(o.key)||/^GA(PivotHead|Slope(Case|Tube|SealOuter|SealInner))/.test(o.key),'Both upper tins and both heat exchangers at their existing bank positions. Flange and head overlaps remain. The STEP contains the revised heads and bails.'],
 ...Object.fromEntries(Object.keys(accessTrials).map(tag=>{
   const hand=tag[2]==='R'?'Right':'Left',front=(tag[1]==='A')===(tag[2]==='R');
   return ['access'+tag.toLowerCase(),[hand+' '+(front?'front':'rear')+' '+(tag[0]==='I'?'inlet':'exhaust')+' · tube',o=>accessPart(o,tag),
    'Trial '+tag+' with the head, case, two flanges and heater elbow. Red marks a tube or seal intersection with the head, flanges or elbow at this sample. All eight routes encounter interference.']];
 })),
 clipwire:['Pushrod tube retaining spring',o=>/^GA(Clip(Spring|Block[AB][12])|BenchShaft[AB]|Slope(Tube|Push)[IE][AB]|RailArm[IE][AB])L$/.test(o.key),'One wire seats in four slotted supports and presses on the four tube lips. Turn the crank to inspect clearance. The lift readout follows cylinder 1.'],
 cliphead:['Retainers · left cylinder head',o=>clipKit(o)&&o.key.endsWith('L')&&!/^GA(ClipBail|RailCover|GridBarrel|SlopeCase)/.test(o.key),'Left bank with the cover and bail removed. Inspect the spring beneath the rocker shafts. The bearing grooves and installed spring shape are estimated.'],
 clipfit:['GA heads with retainers',clipKit,'224 parts at zero cam rise. Explode to compare the bowed cover bails and the separate springs inside. The STEP file contains the twelve retainer and bearing parts.'],
 clipcover:['Bail and cover · left bank',o=>/^GA(ClipBail|Rail(Head|Cork|Cover))L$/.test(o.key),'Explode to inspect the two hinge bores and the formed wire on both cover seats. The exploded view separates components for inspection.'],
 clipbail:['Bail rotation · rigid trial',o=>/^GA(ClipBail|Rail(Head|Cork|Cover))L$/.test(o.key),'Red marks interference during rigid rotation about the hinge pins. The real bail flexes. This trial does not simulate spring force or establish a release path.'],
 clipsection:['Tube withdrawal · cutaway',o=>/^GA(Section(Head|Case)|Slope(Tube|SealInner|SealOuter))IAR$/.test(o.key),'Move the slider to follow the right forward inlet tube through the sectioned case and head. The full castings were checked. The downloads contain the two cutaway solids.'],
 clippull:['Tube withdrawal · full castings',o=>/^GA(RailHeadR|Slope(CaseR|(Tube|SealInner|SealOuter)IAR))$/.test(o.key),'Bench study of the right forward inlet tube. The rocker set, spring and pushrod are removed. The path includes tilt and sideways travel. Vehicle and tool access remain unverified.'],
 railhead:['Revised rocker housing · left head',o=>railKit(o)&&o.key.endsWith('L')&&!/^GA(RailCover|GridBarrel|SlopeCase)/.test(o.key),'Cover removed. At 70.5° inspect the outer exhaust cup against the cork. Lift readings follow cylinder 1. The shaft-to-gasket offset still needs measurement on a GA head.'],
 railfit:['Revised rocker assembly',railKit,'220 parts at zero cam rise. Explode to inspect the mating surfaces on both banks. The 9 mm shaft offset is a fit estimate.'],
 railbox:['Gasket and stamped cover',o=>/^GARail(Head|Cork|Cover)L$/.test(o.key),'Explode the left head to compare the return, gasket and casting. The two diagonal corner pairs follow a cork gasket photograph. The CAD downloads include both banks.'],
 railarm:['Exhaust rocker socket',o=>o.key==='GARailArmEBR','Rotate to inspect the chamfered mouth, rounded heel, lubricating passage and relieved web. The exchange files contain eight arms.'],
 railcycle:['Revised rockers · cylinder 1',o=>/^GA(Slope(?!Tube|Seal).*[IE]AL|Bench(ShaftAL|(Block|Stud|Ring|Nut)A[12]L)|Link(SpreadAL|(Nut|Screw|Thrust)[IE]AL)|RailArm[IE]AL|Tappet[IE]AL)$/.test(o.key),'Move the crank to compare the new sockets and inclined valve travel. The head and cover are hidden. See the earlier rocker motion study for the original contact.'],
 railpull:['Tube access · revised rail',o=>/^GA(RailHeadR|Slope(CaseR|(Tube|SealInner|SealOuter)IAR))$/.test(o.key),'Check independent positions of the forward right inlet tube. The 19 mm trial clears the revised return. Red marks contact in later trials. No continuous removal path has been verified.'],
 linkcycle:['Rocker motion · cylinder 1',o=>/^GA(Slope(?!Tube|Seal).*[IE]AL|Bench(ShaftAL|(Block|Stud|Ring|Nut)A[12]L)|Link(SpreadAL|.*[IE]AL)|Tappet[IE]AL)$/.test(o.key),'Move the crank to follow the tappets, pushrods, crowned screws and inclined valves. Red marks cup interference with the hidden gasket or cover at the nearest tested arm angle.'],
 linkhead:['Rocker motion · left head',o=>o.key.endsWith('L')&&(linked(o)||trialShaft(o)||o.key==='GAFormCorkL'||['GA inclined heads','GA inclined valves','GA inclined pushrods','GA head hardware'].includes(o.group)),'The cover is hidden. Red marks a gasket or cover strike at the nearest of 17 sampled rocker angles. Lift readings follow cylinder 1.'],
 linkfit:['GA rocker assembly',o=>linked(o)||slopeKit(o),'220 parts at zero cam rise. Explode to inspect the cup offsets, shaft supports and cover. The cups interfere during travel. See Rocker motion for the moving study.'],
 linkarms:['GA rocker sets',linked,'Eight drilled rocker arms, spherical adjusters, thin nuts, thrust washers and four spacing springs. The 25 mm screws use plain thread envelopes.'],
 linkpull:['Angled tube withdrawal',o=>/^GASlope(HeadR|CaseR|(Tube|SealInner|SealOuter)IAR)$/.test(o.key),'Compare independent pull and tilt positions for the right forward inlet tube. Red marks overlap. Clear positions beyond a collision do not establish a removal path.'],
 slopefit:['GA inclined valve assembly',slopeKit,'184 parts at closed valves. Explode to inspect the lower shaft row, inclined spring seats and revised tube passages. The positions come from a Type 4 section. Rocker arms and bails are omitted.'],
 slopehead:['Inclined head · left bank',o=>o.key.endsWith('L')&&(trialShaft(o)||['GA inclined heads','GA inclined valves','GA head hardware'].includes(o.group)),'Compare the valve tips with the shaft centerline. The 12.5° inclination is an estimate. The cover, pushrods and tubes are hidden.'],
 slopecycle:['Valve travel · cylinder 1',o=>/^GA(Slope.*[IE]AL|Bench(ShaftAL|(Block|Stud|Ring|Nut)A[12]L))$/.test(o.key)&&o.group!=='GA inclined pushrods','Move the crank through 720° to compare the inclined valves and retainers with the shaft. The earlier lift curve drives this clearance study. Rocker motion remains unverified.'],
 slopegear:['Inclined valve sets',o=>o.group==='GA inclined valves','Inspect eight valve assemblies with seats, guides, springs, retainers and paired keepers. The STEP file contains all 56 solids at zero lift.'],
 slopecase:['Revised tube axes',o=>['GA inclined case','GA inclined pushrods'].includes(o.group),'Follow the eight rods from their original follower centers to the trial cup positions. Explode to inspect the case registers and seals. The STEP and FreeCAD links here contain the case.'],
 slopepull:['Tube and gasket ledge',o=>/^GASlope(HeadR|(Tube|SealInner|SealOuter)[IE][AB]R)$/.test(o.key),'Compare three positions. Each tube follows its own axis to the same ledge. Red identifies the tested metal lip or relaxed seal that overlaps the casting. See Angled tube withdrawal for tilt trials.'],
 gridfit:['GA head stud assembly',gridFrame,'124 parts in a static trial. Explode to see the offset lower studs and cylinder slots. The rocker pad height is provisional. Check shaft interference before using these coordinates.'],
 gridcore:['GA case · stud bores',o=>o.group==='GA case grid','Inspect the outer lower stud bores on the two case halves. The offset is inferred from the deck photographs.'],
 griddeck:['Barrels · lower stud slots',o=>o.group==='GA slotted cylinders'||o.key.startsWith('GAGridStud'),'Both lower slots extend 4 mm so a barrel can occupy either position. Separate the studs to see the slot ends.'],
 gridfix:['GA head fasteners',o=>o.group==='GA head hardware','16 studs with A10.5 washers and 15 mm AF nuts. The 172.5 and 221.5 mm stud lengths come from the parts catalogue. The seating depths need measurement.'],
 gridmount:['Head seats · right bank',o=>/^GA(GridHeadR|Grid(Nut|Stud|Washer)[1-8]R|Bench.*R|PortGuide.*R)$/.test(o.key),'Inspect the nut seats and raised bearing pads. The shaft row is 9 mm higher in this trial. Several seats support only part of the mating face.'],
 gridlimit:['Shaft interference · 360°',o=>/^GA(Bench(ShaftBR|(Stud|Nut|Block|Ring)B[12]R)|(Spring|Valve|Retainer)[IE]BR)$/.test(o.key),'The red shaft intersects both springs and retainers at the trial height. The full valve train remains in the preceding head study. The STEP file shows the fixture at its original height.'],
 gridpull:['Tube travel · offset studs',o=>/^GA(GridHeadR|Path(Tube|SealOuter|SealInner)[IE][AB]R|Grid(Stud|Nut|Washer)[1357]R)$/.test(o.key),'Pull the tubes in steps. Red marks overlap with head fasteners at each sampled position. Hide the head to see the nuts. The relaxed seals are rigid in this test.'],
 portcar:['Complete car · GA head trial',portCar,'Through-bores and service guides at 180°. The previous rocker mounting pattern remains installed. FreeCAD contains the engine at 360°. Compare the separate shaft trial before relying on fit.'],
 portfit:['GA head trial · 720°',portEngine,'Inspect the moving valve gear with revised guides and open tube passages. The shaft spacing trial is separate. Pulling the tubes still exposes a lower head nut conflict.'],
 porthead:['Left head · tube openings',o=>portParts(o)&&o.key.endsWith('L'),'Four full-depth openings on the tube axes. Explode to separate the two sizes of valve guides. The casting, seat depth and head bolt locations need measurements.'],
 portguides:['GA inlet and exhaust guides',o=>/^GA(PortGuide|Valve)[IE]AL$/.test(o.key),'Early GA inlet and 2.0 exhaust guide comparison. Nominal service ODs are 12.11 and 15.11 mm. Display clearance does not specify an installed press fit.'],
 portpull:['Right head · tube withdrawal',o=>/^GA(PortHeadR|Path(Tube|SealOuter|SealInner)[IE][AB]R|(Stud|Nut|Washer)[1357]R)$/.test(o.key),'Move between three measured CAD positions. The red exhaust tubes overlap the outer head nuts during straight withdrawal. Hide the casting to inspect the fasteners.'],
 shaftbench:['Rocker shaft mounting sets',trialShaft,'Four shaft assemblies with stepped 53 mm studs. The 89 mm hole spacing is estimated from a replacement head photograph. Inspect the fit conflict in the next view.'],
 shaftclash:['Stud and head nut conflict',o=>/^GA(Bench(ShaftAR|(Stud|Nut|Block|Ring)A[12]R)|(Stud|Nut|Washer)[13]R)$/.test(o.key),'In the assembled position both red M10 stud ends intersect the head washers and nuts. The casting is hidden. This shaft pattern is excluded from the vehicle.'],
 boxcar:['Complete car · revised GA engine',boxCar,'Vehicle fit trial parked at 180° with the stamped covers. FreeCAD contains the registered drivetrain and structure. STEP contains the revised thermostat cable set. Verify head passages and pulley location before use.'],
 boxpress:['Stamped valve covers',o=>o.group==='GA stamped covers','Formed steel shells with recessed wire seats and continuous cork gaskets. Explode to inspect the return lips and opposite corner radii.'],
 boxfit:['GA engine with stamped covers',boxEngine,'720° motion study with revised heads, covers and rocker cups. The outer pushrod passages have very little margin. FreeCAD opens at overlap. STEP contains the two cover sets.'],
 boxstroke:['Cylinder 1 · revised rocker travel',o=>boxEngine(o)&&/^GA((FormLever|Adjust|Locknut)[IE]AL|RockerShaftAL|FormCoverL|FormCorkL|FormBailL)$/.test(o.key),'Inspect the two rocker cups along the lower lip at each peak. Compare with the earlier rocker and cover view. Lift is estimated.'],
 boxarms:['Forged rocker cups',o=>o.group==='GA forged rockers','Select a rocker and isolate it to inspect the ball seat, oil drilling and reliefs. Positions use the provisional GA bank spacing.'],
 boxseat:['Left head · gasket seat',o=>boxEngine(o)&&/^GAForm(Head|Cover|Cork|Bail)L$/.test(o.key),'Explode to inspect the matching head and cover faces. The gasket uses the 280 × 110 × 4 mm AJUSA profile. Compression under load is unknown.'],
 covertravel:['Cylinder 1 · rocker and cover',o=>/^GA((PathLever|Adjust|Locknut)[IE]AL|RockerShaftAL|CoverL|CorkL)$/.test(o.key),'Looking inside the left cover. Red marks a predicted rocker collision at the lower lip. Compare firing TDC and peak lift. The cover and gasket need measurements.'],
 valvecycle:['GA valve motion · 720°',o=>cycleSet.has(o.key),'Turn the crank through two revolutions. Firing order 1–4–3–2. Timing follows the workshop data. Lift and clearances are estimates. FreeCAD opens at 360°. STEP contains the cam.'],
 valveone:['Cylinder 1 · piston and valves',o=>cycleSet.has(o.key)&&(/^(GAPistonLA|GAPinLA|GARing[123]LA|GARockerShaftAL)$/.test(o.key)||/[IE]AL$/.test(o.key))&&!/^GA(Tappet|PathPush)/.test(o.key),'Scrub the crank or jump to the closest valve approaches near overlap. Gaps use the modeled crown and move with the crank. Dimensions need physical confirmation.'],
 camphase:['Cam timing and followers',o=>cycleSet.has(o.key)&&/^GA(CycleCam|CamGear|CamFast|TimingPinion|Tappet)/.test(o.key),'The 28-tooth pinion turns twice per cam revolution. Each lobe serves opposing tappets. The reconstructed profile is for motion review only.'],
 bankservice:['GA engine with cooling and services',withServices,'Revised 2.0 trial with cooling covers, heater branches, pushrods, plug leads and fuel hoses. The 50 mm bank stagger still needs measurement.'],
 revisedtin:['Cooling tin and plug openings',servicePart('revisedtin'),'Inspect the fan-end transition, sloping plug seats, distributor opening and relief at the flywheel.'],
 bankheater:['Heater connections and shift rod',servicePart('bankheater'),'The left socket is 33 mm farther forward. Check the branch under the head and the clearance above the shift rod.'],
 bankvalves:['Camshaft to rocker arms',servicePart('bankvalves'),'The eight follower stations stay fixed while the pushrods meet the revised rocker cups. This is a static assembly.'],
 bankrod:['One pushrod and rocker',servicePart('bankrod'),'Explode the right exhaust assembly to see the lifter, two sealing rings, tube, 270 mm pushrod and rocker.'],
 bankwires:['Ignition leads and plug boots',servicePart('bankwires'),'Trace each cap tower to its plug connector. Route lengths are estimates for this installation.'],
 bankfuel:['Fuel hoses and pressure signal',servicePart('bankfuel'),'Includes the cold-start feed, crossover, regulator return and manifold pressure hose. Verify on a GA engine before use.'],
 bankfit:['GA cylinder bank registration',bankStudy,'Revised engine trial. Driver side toward the fan. The 50 mm stagger is an estimate. Fuel lines between banks, valve gear and cooling tin still need fitting.'],
 banklayout:['Crankcase, cylinders and heads',o=>/^GAOffset(Case|Head|Barrel|Crank)/.test(o.key),'Plan view with the fan at the top. The crankpins, barrels and head registers follow a 124.5 mm pitch.'],
 bankcrank:['Staggered crank and pistons',o=>bankStudy(o)&&(/^GA(Offset(Crank|Barrel)|Main)/.test(o.key)||o.group==='GA piston group'),'Rotate the crank to inspect the 71 mm stroke. Explode to see the shells, rods, wrist pins and ring packs.'],
 bankinlet:['Revised runners and injectors',o=>bankStudy(o)&&/^(GAOffset(Head|Box)|In|Jet|Gas|VacNeck|TBSeal)/.test(o.key),'Driver-side boots sit toward the fan. The fuel rails move with the injectors. Cross-car hoses are omitted.'],
 bankout:['Revised exhaust at both heads',o=>bankStudy(o)&&/^(GAOffset(Head|HX)|HX|Hung|FlowPlate)/.test(o.key),'Four primaries and heater jacket openings follow the revised ports. The rear flanges stay at the existing hanger.'],
 bankbarrel:['94 mm cylinder and cooling fins',o=>o.key==='GAOffsetBarrelRA','Inspect the skirt scallops, side flats, stud channels and stepped cooling fins. The fin profile is estimated from replacement parts.'],
 breatherfit:['Fan-end filler and intake fit',breatherFit,'Photo-based fit trial with the revised heads, fuel return and air cleaner. The oil cap clears a 40 mm vertical lift in this model.'],
 oilpath:['Filler, breather and throttle',o=>o.group===breatherGroups[0]||o.key.startsWith('GABreathe')||['VacNeck','TBSeal'].includes(o.key),'Follow the red breather hose to the plenum. The filler position still needs measurement on a GA case.'],
 towercase:['Breather pad on the crankcase',o=>breatherGroups.slice(0,2).includes(o.group),'Explode to inspect the opening, pivot holes, wire bail and gasket on the two crankcase halves.'],
 freshplenum:['Staggered air distributor',o=>o.key==='GABreatheBox','Four runner outlets, throttle seat, cold-start opening, idle bypass, breather and three vacuum ports. The shell contour is estimated.'],
 revisedair:['Idle valve and bypass hoses',o=>o.group===breatherGroups[4]||['BoxPan','BoxCover','GABreatheBox','GASeatReturn'].includes(o.key),'Check the auxiliary air return beside the fuel line. The valve still needs a measured bracket position.'],
 plugreview:['Inclined plugs and revised cooling tin',plugReview,'Second trial. The four washers seat on the heads and all nine earlier overlaps clear in this arrangement. Bore directions and the distributor opening still need measurement.'],
 sparkplug:['Spark plug section',o=>o.group==='GA spark plugs'&&o.key.endsWith('1'),'Explode to see the shell, washer, insulator, central electrode, ground strap and terminal. The thread is a smooth M14 envelope.'],
 plugbank:['Right bank plug installation',o=>['GASeatHeadR','GASeatTinR','GAFlapGuide'].includes(o.key)||seatingGroups.slice(1).includes(o.group)&&o.key.endsWith('4')&&!o.key.startsWith('FireWire'),'Cylinder 4 at the oil cooler guide. The water cap sits on the outer bend. Explode for the connector and washer.'],
 plugtin:['Head seats and cooling covers',o=>o.group==='GA plug seating'&&o.key!=='GASeatReturn','Provisional 45° inclination and 9° splay. The right cover includes the distributor opening through the stamped rib.'],
 oilfiller:['Oil filler and breather',fillerParts,'The cork gasket is 105 × 62 × 3 mm. The tower follows the case pad. Check the separate fit comparison before using this layout.'],
 pcv:['Crankcase ventilation valve',o=>o.group==='GA crankcase valve'&&o.key!=='VentHose','Explode to see the seal, knurled retainer, plunger and spring. The moving components illustrate the valve and have no calibration.'],
 fillerfit:['Oil filler and intake conflict',o=>fillerParts(o)||['RegCaseL','RegCaseR','AuxGADistributor','TBHousing','TBSeal'].includes(o.key),'Unresolved. The oil filler passes through the plenum and throttle. Both case halves support the cork gasket. Verify tower and induction locations before assembly.'],
 canister:['Activated carbon canister',o=>o.group===emissionGroups[0]&&!o.key.startsWith('VaporLine'),'Replacement canister study. Explode to inspect the end caps, vapor ports, filter pads and carbon bed.'],
 flashback:['Flashback arrestor',o=>o.group===emissionGroups[1]&&!o.key.startsWith('VaporLine'),'The two head branches share a screened chamber with the cleaner port. The perforations represent the screen.'],
 vaporlines:['Evaporation and head vent hoses',o=>emissionGroups.includes(o.group),'Separate bench layouts. Hoses 1–6 follow the late 1974 chart. The free ends show developed length only.'],
 sparkfit:['GA ignition and vacuum fit',o=>sparkPart(o)||sparkContext.has(o.key),'Comparison only. Inspect the distributor stem at the cooling tin and the front right plug at the flap guide. The installed car retains the previous intake.'],
 ignition:['Ignition system',o=>sparkGroups.slice(0,3).includes(o.group),'Explore the distributor, coil and five leads. Firing order 1–4–3–2. Wire paths and mounting locations are provisional.'],
 distributor:['Ignition distributor',o=>o.group===sparkGroups[0],'039 905 205 A. Explode to inspect the pulse sender, dual vacuum unit, rotor and cap.'],
 igncoil:['Ignition coil',o=>o.group===sparkGroups[1],'12 V coil with clamp, high tension socket and two primary terminals. Check the can diameter and bracket on your car.'],
 plugleads:['High tension leads',o=>o.group===sparkGroups[2],'Four plug leads and coil cable. Inspect the 62 mm connectors for cylinders 1 and 3. Cable lengths are routing estimates.'],
 vacuum:['Late 1974 vacuum routing',o=>sparkGroups.slice(3).includes(o.group)||o.group===sparkGroups[0],'Hoses 10–15 follow the late 1974 chart. The short advance vent ends open. Manifold and throttle port positions need measurement.'],
 mps:['Manifold pressure sensor',o=>o.group===sparkGroups[3],'039 906 051. Explode for the aneroid cells, armature, primary and secondary windings, diaphragm and stop.'],
 decel:['Deceleration valve',o=>o.group===sparkGroups[4],'039 133 551. The axial outlet returns to the manifold. Filtered air enters at the side. Inspect the diaphragm and spring by exploding the assembly.'],
 breathing:['GA intake and fuel system',o=>djetInstalled(o)||engineHeads(o),'The air cleaner is turned 10° around the throttle axis to clear the rain tray. Inspect the fuel, idle air and throttle groups separately. Trial installation.'],
 airbox:['Air cleaner and cartridge',airBox,'Explode the ribbed cover, cartridge, tray, clips and throttle coupling. The replacement element sets the scale.'],
 idleair:['Auxiliary air circuit',o=>airBox(o)||o.group==='GA idle bypass'||o.key==='AuxGADistributor','Late 1974 hose layout. Inspect the inlet elbow, rotary shutter and bypass to the air distributor.'],
 coldstart:['Cold-start valve and feed',o=>o.group==='GA cold start'||o.key==='GasRailL','Follow the 17 inch feed from the left rail to the valve. The plug and seat are estimates.'],
 linkage:['Throttle linkage',o=>o.group==='GA throttle linkage'||throttlePart(o),'Cable end, trunnion, support and 102 mm return spring. Static placement only. Pedal travel and preload remain unknown.'],
 loopfit:['Fuel system on the intake',o=>inductionSet(o)||engineHeads(o),'Compare the rerouted 820 mm return with the runners and inspect four 76.2 mm elbows. Select GA intake and fuel system for the cold-start branch.'],
 fuelloop:['Fuel rail and return parts',fuelStudy,'The 210 mm supply and 820 mm return include their socket engagement. The upper pipe bends and rail pitch are provisional.'],
 fuelpath:['Fuel delivery and pressure regulation',o=>fuelStudy(o)||jet(o)||regulator(o),'Two distributor tubes, crossover, injector elbows and pressure regulator. Inspect the left rail takeoff in Cold-start valve and feed.'],
 flowfit:['Heater connections in place',o=>flowPart(o)||flowRefs.has(o.key),'Inspect the two S-shaped branches over the engine bar. Each J-pipe seats 13 mm into its socket. The airflow and casting profiles need physical verification.'],
 heaterflow:['Fan housing and heater branches',flowPart,'Explode to inspect the lower ports, covers, screws, J-pipes and open exchanger plates.'],
 intakefit:['GA induction on the heads',o=>runnerPart(o)||throttlePart(o)||jet(o)||['GAHeadL','GAHeadR'].includes(o.key),'Earlier fit study. The original regulator hose crossed this intake. See Fuel system on the intake for the revised routing.'],
 induction:['Intake runners and air distributor',runnerPart,'Paired runners, three-stud gaskets, sleeves and injector hardware. The estimated 36 mm bore needs measurement.'],
 retainer:['Left injector retainers',o=>o.group==='GA inlet L'||(jet(o)&&o.key.at(-2)==='L'),'Explode to inspect both inclined injectors, the inner seals, support rings and M6 retaining hardware.'],
 throttle:['GA throttle body',throttlePart,'Nominal 45 mm throttle. Inspect the spindle, brass disc, cable lever, return spring and switch. External dimensions are provisional.'],
 injection:['D-Jet fuel system on the bench',o=>jet(o)||regulator(o)||o.group===railGroup,'Four injectors on the rail axes, with 24.7 mm open between each pair of hose ends. Regulator shown separately.'],
 injector:['GA injector and seats',o=>jet(o)&&o.key.endsWith('LF'),'Explode to inspect the nozzle, inner seal, outer cushion, green connector, twin contacts and inlet.'],
 injectors:['Four GA injectors',jet,'Bench positions follow the trial rail pitch. Hoses, wiring and mounting plates are omitted.'],
 fuelreg:['D-Jet pressure regulator',regulator,'Inspect the rolled cover, axial outlet, radial inlet, insulator and adjuster. External study only.'],
 branches:['Lower heater branches',heatGuide,'Two fan connections with removable covers. Their bench positions do not establish installed routing.'],
 guideleft:['Left branch and inspection lid',o=>heatGuide(o)&&o.key.endsWith('L'),'Inspect the lower duct, J-pipe socket, cover, gasket and two M6 screws.'],
 guideright:['Right branch and inspection lid',o=>heatGuide(o)&&o.key.endsWith('R'),'Numbered cover option through GA 012220. Confirm engine number before selecting a lid.'],
 branchfit:['Earlier heater interface check',o=>heatGuide(o)||guideRefs.has(o.key),'Trial against the closed exchanger plates. The fan openings and J-pipes do not line up. See the guide for measured offsets.'],
 fuelrails:['D-Jet fuel rails',o=>o.group===railGroup,'Bench view. The left distributor has the pressure port, M4 plug and sealing ring. Spacing and pipe bends are estimates.'],
 hangerdrive:['Drivetrain with supported exhaust',hangerDrive,'973 parts including the revised side-shift cover, hanger, matched joints and rear pump hardware. Verify the mounting planes before fabrication.'],
 connections:['Drivetrain with rear plumbing',connectedDrive,'946 parts. Review the heater blower, revised rear lines and trial shift socket. The hanger is excluded.'],
 blower:['Auxiliary heater blower',o=>o.group===connectionGroups[1],'Single outlet to the left J pipe. Right inlet capped. Lower ducts and mounting dimensions need confirmation.'],
 fuelplumbing:['Rear fuel plumbing',o=>o.group===connectionGroups[0]||o.group===exhaustGroups[4]||o.group===rearGroups[1]&&o.key!=='PumpShelf','Follow suction, delivery and return. The rail and regulator ends are provisional.'],
 hanger:['Earlier hanger trial',o=>o.group==='Hanger trial','Not installed. Compare the pressed support and its relocated washers and nuts.'],
 hangerfit:['Earlier hanger conflict',o=>o.group==='Hanger trial'||/^(ForkCover|HXRear[LR]|JointStud(L3|R1)|Silencer(Can|Flange[LR])|HXGasket[LR])$/.test(o.key),'The hanger seats on both exchanger flanges but intersects the transmission cover. Do not use for fabrication.'],
 shifttravel:['Shift travel · relieved socket',o=>linkage(o,'TrialSocket'),'Estimated ball travel and axial offset. Compare with the original socket study. Gear engagement and retention are unverified.'],
 shiftoriginal:['Shift travel · original socket',o=>linkage(o,'LinkCup'),'Baseline CAD socket binds against the stem in 14 of 15 trial positions. The sampling range is provisional.'],
 gaexhaust:['Earlier exhaust and heat exchangers',hotSide,'Choose a heat exchanger or the muffler beside Explode. The two jackets open around four separate pipes. See the separate hanger trial. The silencer is hollow.'],
 exhaustfit:['Exhaust under the car',o=>hotSide(o)||['B10','R05','ForkCover','GAHeadL','GAHeadR','SupportBar','LinkRod','HeatBoxL','HeatBoxR'].includes(o.key),'Inspect the left outlet through the apron and the four head connections. These are static assembly positions.'],
 leftheat:['Left heat exchanger',o=>o.group===exhaustGroups[0]||o.key==='HXGasketL','Split the jacket with Explode to see both primaries. The forward pipe bends around the rear port.'],
 rightheat:['Right heat exchanger',o=>o.group===exhaustGroups[1]||o.key==='HXGasketR','Compare the front elbow and the staggered head ports with the left exchanger.'],
 primaries:['Exhaust pipes and head seats',o=>/^HX(Pipe|Ear|Seal|Rear|Gasket)/.test(o.key)||['GAHeadL','GAHeadR'].includes(o.key),'The tube axes follow the port bores in the current heads. Verify port pitch, pipe diameters and sealing depth against original parts.'],
 muffler:['GA muffler and outlet',o=>o.group===exhaustGroups[2]||o.group===exhaustGroups[3],'Twin inlet flanges, six M8 studs, a transverse can and a 48 mm left outlet. The empty casing is for exterior review.'],
 fuelrear:['Rear filter and three-port pump',o=>o.group===exhaustGroups[4]||o.group===rearGroups[1],'MAHLE KL 11 replacement with a 300 mm suction hose. See Rear fuel plumbing for the extended lines.'],
 filteronly:['KL 11 replacement filter',o=>o.row==='P152-50'&&exhaustParts(o),'Replacement envelope with two 8 mm nipples. The Porsche catalog drawing shows a different casing. Internal media omitted.'],
 exhaustdrive:['Drivetrain with GA exhaust',exhaustDrive,'927-part cabin and drivetrain assembly with the lower firewall, feed and return tubes, heater controls and GA exhaust.'],
 servicedrive:['Drivetrain with rear services',serviceDrive,'Cabin and drivetrain with the revised tunnel and firewall, side shift, fuel pump and heating system.'],
 servicelayout:['Rear services',rearService,'Select a group beside Explode to separate just the linkage, pump, controls or valves. The three panels carry trial holes.'],
 shiftrod:['Side shift through engine bar',o=>o.group===rearGroups[0]||['SupportBar','ShiftBall','ShiftConsole','SelectorFork'].includes(o.key),'The static rod clears the 56 mm throat by 18 mm. The selected gear and swept envelope remain unverified.'],
 rearflow:['Three-port fuel pump',o=>o.group===rearGroups[1],'1974 GA rear installation. The three ports are suction, delivery and return. The two straps have no separate part number in this catalog.'],
 pumpfit:['Fuel pump under right shelf',o=>o.group===rearGroups[1]||o.key==='PumpShelf','Look up from below at the rubber mounts and trial shelf holes. The fuel hoses are not installed.'],
 flappers:['Heater valves and ducts',o=>o.group===rearGroups[2]||/^HeatPin/.test(o.key),'Inspect the vent necks, valve spindles and the 260 mm left and 290 mm right ducts. The body ends are open.'],
 heating:['Heater cables and lever',o=>[rearGroups[2],rearGroups[3]].includes(o.group),'Two branches of a single cable pass through the firewall to the flapper arms. The routing and lever angle are provisional.'],
 powerfix:['Engine and gearbox supports',lateSupport,'The side-shift bar and both transmission hangers share the axle-based layout. Explode to separate the hardware. The trial position needs an original shell survey.'],
 enginebar:['Engine bar and isolators',engineSupport,'The linkage passes through the flared opening on the driver side. Each rubber mount has two separate bonded plates and studs.'],
 barsolo:['Side-shift engine bar',o=>o.key==='SupportBar','914 375 161 05. Inspect the drafted shift passage, tapered I-section, oil filter offset and four mounting bores. The overall span needs measurement.'],
 gearfix:['Transmission mounts and fork',gearSupport,'Two slotted forks, hanging mounts and the rear floor support. Explode to see the flange ribs, rubber reliefs and M12 sleeve.'],
 gearinsert:['Right transmission mount',o=>o.group===detailGroups[1]&&o.key.endsWith('R'),'Three modeled components represent one bonded mount. Check the reliefs, sleeve height and the two flange holes on an original part.'],
 supportdrive:['Drivetrain with late mounts',revisedDrive,'817-part native assembly. View from below to inspect the bar, both engine cushions and the transmission hangers.'],
 baseline:['Original master assembly',o=>o.base,'Earlier registration retained for comparison. The late mounts are in Complete car.'],
 corrected:['Body registration',bodyTrial,'1974 US exterior trial · 4095 mm over guards, 2450 mm wheelbase. Estimated 827 / 818 mm split. Includes the wheelhouses and consoles. STEP contains the new skins and hinge posts.'],
 doorstations:['Door and pillar stations',o=>/^(FitU05|U11|E03|E04)[LR]$/.test(o.key),'Switch land to striker recess 1039 mm. Hinge holes 1503 mm across. Door station estimated from two side elevations. STEP contains the new skins and hinge posts.'],
 revisedwheel:['Revised wheel clearance',o=>['SportRR','RubberRR','FitR06R','FitR07R','FitR08R','FitR12R','FitR13R','FitR14R','FitU14R','FitU15R'].includes(o.key),'Fixed hub and zero toe. Rail reading at X 1940, Z 400. No travel or loaded tire model. STEP contains the revised rear structure.'],
 newrail:['Revised tire and rail',o=>['SportRR','RubberRR','FitR06R'].includes(o.key),'Tilt the wheel around the fixed hub. Section reading at X 1940, Z 400. STEP contains the revised rear structure.'],
 consolefit:['Rear console placement',o=>/^FitR0[678]R$/.test(o.key),'Right side. Rail, pivot ear and three-boss plate. X 1540 is a packaging estimate. Factory jig coordinates remain open.'],
 archfit:['Revised wheelhouse',o=>/^Fit(U1[45]|R1[234]|E02)R$/.test(o.key),'Right side. Explode to inspect the concentric bead, aperture, tower and both inner panels. STEP contains both crowns and cheeks.'],
 powertrain:['Engine to rear hubs',o=>gaPart(o)||drivePart(o),'GA 2.0 with clutch, transmission case and rear axles. Mounts, internal transmission gearing and accessories remain open.'],
 engine:['GA 2.0 engine',gaPart,'1974 US flat four. Explode to separate the heads, barrels and split case. Dimensions outside the documented interfaces are provisional.'],
 gacase:['Split crankcase',o=>o.group==='GA crankcase','Explode the two castings to see the bearing webs, cylinder registers and cam tunnel.'],
 crank:['Crank and pistons',gaMoving,'71 mm stroke, 131 mm rods and 24 mm pins. Move Crank to inspect the slider-crank motion. No continuous clearance or timing validation.'],
 piston:['Piston and barrel',o=>o.key==='GABarrelAR'||o.group==='GA piston group'&&o.key.endsWith('RF'),'94 mm cylinder and dished piston. Use Explode to see the pin, ring lands and rod shells.'],
 oil:['Oil service parts',oilPart,'Pump, filter, strainer, sender and both pressure valves. Static layout with the case hidden. Oil galleries and pickup are incomplete.'],
 wheelcheck:['Rear tire interference',o=>['RubberRR','SportRR','TubR06R','R08R','R12R','R13R','R14R'].includes(o.key),'Right side, hub fixed. The four red panels intersect the tire upright and at −30′. The rail also intersects at −30′. Probe at X 1940, Z 400. STEP contains the wheel set.'],
 railcheck:['Rear tire and rail',o=>['RubberRR','SportRR','TubR06R'].includes(o.key),'Tilt the wheel about its center. The readout measures the lateral gap at X 1940, Z 400. Negative means the tire enters the rail. STEP contains the wheel set.'],
 gutter:['Front trunk gasket and gutter',gutterFrame,'Hood removed. Inspect the sealing frame, pressed channels and separate fuel tank divider. Surrounding panels are references. STEP includes only the new pieces.'],
 lamptravel:['Right headlamp travel',o=>(liftPart(o)||liftDrive(o))&&o.key.endsWith('R')&&o.key!=='F05R','Move the slider to operate the crank, rod, carrier and lid together. The open side exposes the pivots. See Both headlamps for the front panel.'],
 liftpair:['Both headlamps',o=>liftPart(o)||liftDrive(o),'31 sampled positions in the revised wells. Static panels include the upper reliefs under the brows. Pivot spacing, stops and mounting heights need measurement.'],
 pivotinner:['Three-screw inner pivot',o=>pivotView(o,'Inner'),'Trunk side. Explode to see the three-hole backing plate, J6.4 washers, M6 screws, journal and flanged sleeve.'],
 pivotouter:['Two-screw outer pivot',o=>pivotView(o,'Outer'),'Wheelhouse side. Two-hole backing plate and stepped bracket on the extended casing. Pin diameter and screw pitch are estimates.'],
 liftpod:['US sealed beam and carrier',o=>o.group==='Moving headlamps'&&o.key.endsWith('R'),'Closed right pod. Explode to inspect the beam, retainer, cup, revised black surround and carrier.'],
 sweep:['Wipers on curved glass',o=>bladePart(o)||wipePart(o)||surroundKeys.has(o.key)||['U01','JetTipL','JetTipR'].includes(o.key),'Move Crank to sweep both 350 mm blades. The arms hinge above the cowl. The rubber follows the modeled glass with a 0.4 mm display offset. Park and reach need measurement.'],
 bladeparts:['Wiper arms and blades',bladePart,'Explode the parked pair to inspect the hinge, spindle fastening, spring channel, carrier and molded lip.'],
 distribution:['Ventilation boxes and ducts',o=>ductPart(o)||intakePart(o),'Explode to inspect the two rocking vanes, split outlets, brackets, flexible blower hoses and drain junction.'],
 drainfit:['Drain routing behind tank',o=>o.group==='Plenum drains'||['AirBox','AirScroll','FuelCell','FuelBand'].includes(o.key),'View from the cabin side. The left tee follows the tank recess beside the steering shaft. The body exit and hose sizes need verification.'],
 washroute:['Washer lines and jets',o=>o.group==='Washer system'||o.group==='Washer bottle','Late black jets and a three-way check valve. The air line ends above the spare. Two open water lines lead toward the column valve.'],
 tankloops:['Under-tank hose loops',o=>o.group==='Fuel tank fittings'||['LoopFeed','LoopReturn'].includes(o.key),'The larger screened feed takes a 390 mm hose. The 440 mm return loops the other way. The bend radii, insertion depths and clamps need verification.'],
 fuelrun:['Fuel lines through tunnel',o=>['Tunnel fuel lines','Tunnel apertures'].includes(o.group)||['TubC03','TubClutchTube','TubThrottleTube','SelectorRod','PipeFeedTube','PipeReturnTube'].includes(o.key),'Underside of the center tunnel. The 8 and 10 mm sleeves sit in provisional rear wall holes. The pipes stop before the engine bay hoses.'],
 circuits:['Front circuits in place',o=>cowlPart(o)||ductPart(o)||o.group==='Washer system'||['FuelCell','FuelBand','FuelExpansion','FuelCap','LoopFeed','LoopReturn'].includes(o.key),'Cowl and surrounding panels hidden. Inspect the intake, linkage, washer runs and fuel loops together. These are image-based packaging studies.'],
 cowlbay:['Front compartment services',o=>cowlPart(o)||fuelPart(o)||['StowDivider','U18','F05L','F05R','F06L','F06R','TankDivider'].includes(o.key),'Cowl removed to show the intake, wiper drive and washer bottle beside the fuel tank. The previous trough is available in the earlier fuel bay study.'],
 airintake:['Fresh air inlet and drains',intakePart,'Explode to see the late seal, grille, six clips, twin drains, sealing ring and centrifugal blower.'],
 airfan:['Blower and impeller',o=>o.group==='Fresh air blower','Twin tangential outlets and 32 curved blades. Explode for an internal view. Diameter, blade count and scroll profile need measurement.'],
 wipers:['Wiper drive travel',wipePart,'Move the crank through one revolution. The linkage follows the two cowl holes. This trial checks the drive beneath the panel. See Wipers on curved glass for the external arms.'],
 wiperfit:['Wipers below the cowl',o=>wipePart(o)||intakePart(o)||o.key==='U01','Underside view. The lever sweep clears the folded cowl in the sampled positions. The two journals are 364 mm apart in this model.'],
 wiperparts:['Wiper drive and bushes',wipePart,'Explode the stationary assembly to inspect the two washer and grommet stacks, clamp nuts and caps.'],
 washer:['Windshield washer bottle',o=>o.group==='Washer bottle'||['F06R','FuelExpansion','AssistCoilR'].includes(o.key),'The pressure bottle fits beside the right strut tower. Its mounting ear, capacity and cap angle need measurement.'],
 pipes:['Tank supply and return',o=>o.group==='Fuel tank fittings','The screened connection is the larger feed. Explode to separate the union nuts, bent tubes and sealing rings. Threads and hoses are omitted.'],
 fuelfit:['Fuel unions under the tank',o=>o.group==='Fuel tank fittings'||o.key==='FuelCell','Pan and firewall hidden. Hide the tank to inspect the strainer. See Fuel lines through tunnel for the trial routing.'],
 fuelbay:['Fuel tank in the front bay',o=>fuelPart(o)||['F05R','F05L','F06R','F06L','StowDivider','U18','U02','TankDivider'].includes(o.key),'1974 US photo study. The hood and cowl are hidden. Inspect the expansion tank, centre band and the trough behind the tank.'],
 fueltank:['Fuel tank assembly',fuelPart,'Explode to separate the sender, reservoir, cap, strap and side buffers. Tank capacity is a scale check. No dimensions have been verified on a car.'],
 fuelmount:['Fuel tank mountings',o=>o.group==='Tank retention'||['FuelCell','StowDivider','U18'].includes(o.key),'Inspect the bridge over the pinch seam, tension screw and slotted rubber buffers. The end tabs are trial contact surfaces.'],
 filler:['Expansion tank and filler',o=>o.group==='Filler and vent','Explode to inspect the recessed filler neck, eight socket screws and the two seals. The neck belongs to the expansion tank in plate 201-05.'],
 fuelsender:['Fuel level sender',o=>o.group==='Tank sender','Five-screw sender and seal. The tube length and bolt clocking need measurement.'],
 fuelcheck:['Both sides of the divider',o=>fuelPart(o)||['StowTire','StowRim','StowPan','StowDivider','TankDivider'].includes(o.key),'Side view of the spare tire and the tank. Rotate to inspect the revised lower pressing. The earlier divider is excluded.'],
 fuelshaft:['Tank and steering shaft',o=>o.key==='FuelCell'||fuelColumn.includes(o.key),'Underside view of the steering recess. The column and rack are static references.'],
 sparefit:['Spare wheel in front trunk',o=>stowPart(o)||['LiftNose','LiftWellL','LiftWellR','BayBraceR','BayBraceL','F05L','F05R','BayTube','BayWire','TroughNose'].includes(o.key)||o.group==='Nose plugs','Fifth 5½J × 15 wheel and 165 R15 tire. The lower divider position and wheel tilt are fit estimates. Hide the wheel to inspect the floor.'],
 spareclamp:['Spare wheel hold-down',o=>o.group==='Spare wheel installation'&&o.key!=='StowTire','Explode to inspect the bridge, captive nut, centre clamp and trial screw. The clamp profile and fastener length need measurement.'],
 towfit:['Front towing lug',o=>o.group==='Front tow attachment'||o.key==='StowPan','Underside of the revised pan. Check the lug-to-bracket joint and saddle lands. No load rating or weld specification.'],
 stowfloor:['Spare well and divider',o=>o.group==='Spare wheel panels'||['StowBridge','StowNut','StowSaddle','StowEye','F08L','F08R'].includes(o.key),'The revised centre draw and lower divider retain the original rack shelf and suspension hole positions.'],
 stowcompare:['Original divider conflict',o=>['F04','StowTire','StowRim','StowPan'].includes(o.key),'Control view. The earlier bulkhead cuts through the wheel. Select Spare wheel in front trunk to see the relieved lower panel.'],
 frontbay:['Front trunk floor and lamp wells',o=>bayPiece(o)||nosePiece(o)||['TroughNose','TroughStepR','TroughStepL','TroughSideR','TroughSideL','F05R','F05L','F08L','F08R','F04'].includes(o.key),'New floor, wells and US corner reinforcements in the revised nose. Weatherstrip seat span 776 mm. Select Original nose comparison to see the earlier gaps.'],
 baypan:['Spare wheel floor',o=>o.group==='Spare wheel floor'||o.group==='Nose pressing'||o.group==='Nose plugs','Turned front edge and drawn spare recess with bridge and nut. Steering shelf and six suspension bores retained. Verify the wheel centre on a car.'],
 lampwell:['Right headlamp well',o=>rightWell(o)||o.key==='TroughStepR','Motor register, adjusting slots, formed shelf with twin drains and upper weatherstrip seat. Use Explode to separate the tube flanges.'],
 baybrace:['Right corner reinforcement',o=>rightWell(o)||o.key==='BayBraceR','US front reinforcement with three pierced beads and a turned curved edge. Inspect the attachment to the inboard wall.'],
 baycable:['Release around left well',o=>bayPiece(o)&&(o.key.endsWith('L')||o.group==='Lamp well cable route')||['TroughStepL','F05L'].includes(o.key),'Alternative guide and wire around the left well. Trial bend only. The original route under Front release cable crosses both pocket walls.'],
 lampfit:['Closed headlamp comparison',o=>rightWell(o)||rightLamps(o)||['F05R','NosePanel','E07R','BrowR'].includes(o.key),'Static check only. Existing lamp parts still intersect the nose pressing and wheelhouse. Hide the cover to inspect the motor and pivot.'],
 crosspanel:['Front cross panel',o=>nosePiece(o)||o.group==='Lower hood lock'||o.key==='TroughNose','1972–74 pressing, nine recessed caps, latch saddle and fasteners. Use Explode or choose Bare nose pressing to see the aperture row.'],
 nosebare:['Bare nose pressing',o=>o.key==='NosePanel','The lower channel follows the nine-hole replacement panel. The height, end rake and spacing are estimates.'],
 lockseat:['Lower lock mounting',o=>['Lock saddle','Lock screws','Lower hood lock'].includes(o.group),'Three screw stacks through the slotted ears. Explode to inspect the folded saddle and its bearing pads. The hole pattern needs measurement.'],
 noseplug:['Front panel plug',o=>o.key==='NoseCap5','The two lips straddle the flared opening. Groove width, retention and rubber compression need verification.'],
 nosecheck:['Original nose comparison',o=>nosePiece(o)||['TroughNose','F07L','F07R','F01','E07L','E07R'].includes(o.key),'The older pockets overlap this pressing and the pan sits below it. Use this comparison to locate the remaining fit problems.'],
 hoodtrace:['Revised hood opening',o=>traceKeys.has(o.key),'Revised hinge throats on the original pin axis. The slider reports the full rigid set. First sampled cowl contact at 74°. Springs and lock engagement excluded.'],
 tracehinge:['Revised left hinge',o=>['TraceArmL','HingeBaseL','HingePinL','AssistCoilL','AssistSeatL'].includes(o.key),'The new throat follows two arm photos. Slot spacing, spring load and the physical stop need measurement.'],
 hoodopen:['Front hood opening',o=>openingKeys.has(o.key),'Move the lid through sampled positions about the hinge pins. Contact refers to the full rigid set, even when parts are hidden. Seals, springs and the lower lock are excluded.'],
 lowerlock:['Lower hood latch',o=>o.group==='Lower hood lock','View from inside the trunk. Explode to separate the fork, lever, retainer, two pivots and return coils. The slot pattern is estimated.'],
 lockpair:['Hood lock alignment',o=>['Lower hood lock','Front lid latch'].includes(o.group),'Closed crossbar trial. Hide the pressing to see the fork. Engagement and release travel are unverified.'],
 pullroute:['Front release cable',o=>['Front release cable','Lower hood lock'].includes(o.group)||['TroughSideL','TroughBucketL','TroughStepL','TroughNose','FitE01L','F06L'].includes(o.key),'Wire inside the guide on the driver side. Hide the wing to inspect the route. The firewall exit and handle end are provisional.'],
 hoodsprings:['Hood spring pair',o=>o.group==='Front hood assistance'||o.group==='Front lid hinges'||['F06L','F06R'].includes(o.key),'Late extension springs in the closed pose. The three-notch anchor and spring winding are estimates. No preload or force has been measured.'],
 springend:['Left hood spring',o=>o.key.endsWith('L')&&(o.group==='Front hood assistance'||o.group==='Front lid hinges'||o.key==='F06L'),'Trace the bent wire from the middle notch to the hinge eye. Use Explode to separate the anchor and spring.'],
 hood:['Front hood underside',o=>hoodPiece(o)||o.key==='FitE05','Eight pressed openings, upper lock and both hinges in the revised body frame. Explode to separate the inner and outer panels.'],
 hoodframe:['Inner hood stamping',o=>o.key==='HoodWeb','One continuous pressing with draw walls, return flanges and six mounting openings. Depth and material thickness are estimates.'],
 hoodhinge:['Right front hood hinge',o=>o.group==='Front lid hinges'&&o.key.endsWith('R'),'Slotted mounting shelf, reinforced arm, stationary plate and shoulder bolt. Static comparison only.'],
 hoodlatch:['Upper hood latch',o=>o.group==='Front lid latch','Reinforcement, lock plate, striker, pivoted catch, coil and two M6 fastener stacks. Use Explode to inspect the rivets and spring.'],
 hoodbed:['Hood and sealing frame',o=>hoodPiece(o)||gutterPart(o),'The cowl lip intersects the undeformed stamping locally. The tank strip has a 10.11 mm gap at the middle probe. Compression is unknown.'],
 gutterfit:['Closed front lid comparison',o=>gutterFrame(o)||hoodPiece(o)||o.key==='FitE05','Revised inner and outer panels against the seal bed. Local cowl rubber contact remains unresolved. Hide the lid skin or use Explode.'],
 drains:['Headlamp pocket drains',o=>drainPiece(o)||['F07R','F07L'].includes(o.key),'Four open tubes in the original pocket frame. PET gives two of each suffix. Their positions and lengths need confirmation.'],
 drainpipe:['Headlamp drain tube',o=>o.key==='BucketDrainInnerR','Formed entry lip, 8.2 mm clear bore and 9.8 mm shank in the model. The part number assignment is provisional.'],
 lidseal:['Front trunk sealing frame',o=>o.group==='Front lid seal','One service gasket shown as eight runs. The crosswise tank strip is a separate seal.'],
 trough:['Front rain gutter',o=>o.group==='Front rain gutter','Channel returns of the front panel, wheelhouses and headlamp boxes. The rear channel is already formed in the cowl.'],
 sealprofile:['Headlamp gutter and lip',o=>['SealStepR','TroughStepR'].includes(o.key),'Right headlamp ledge. Explode to separate the stepped rubber foot and lip from the folded steel return.'],
 divider:['Fuel tank divider seal',o=>o.key==='TankDivider'||o.key==='F04','The center grips the existing steel flange. Tower returns and contact with the lid need measured sections.'],
 boge:['Boge rear dampers',bogePart,'Loose pair with separate cap, rod, guide and lower eye parts. Display length only. The provisional pin stack is too short.'],
 damper:['Right rear damper',o=>bogePart(o)&&o.key.endsWith('R'),'Explode to inspect the exterior parts. The tube represents a closed hydraulic unit.'],
 damperfoot:['Boge lower eye',o=>/^Boge(Eye|Bush|Sleeve)R$/.test(o.key),'Bonded rubber eye and steel sleeve. Estimated 32 mm sleeve exceeds the current pin allowance by 13.5 mm before tip projection.'],
 damperhead:['Boge rod and cap',o=>/^Boge(Rod|Cap|Guide|Wiper)R$/.test(o.key),'M12 × 1.5 stud with wrench flats, stepped cap, rod scraper and crimped guide.'],
 sway:['Rear sway bar assembly',swayPart,'Optional 16 mm stabilizer with early mounts. Detached study with two previously modeled shock pins. STEP contains the 23 new parts.'],
 swaybar:['16 mm rear bar',o=>o.key==='SwayBar','Plan shape from two photographs. Bar height, span and drop are provisional. The outer balls belong to the bar.'],
 swaylinks:['Right drop link and sockets',o=>o.group==='Sway links'&&o.key.endsWith('R'),'Explode to see the eye rings, blended stem and both spherical socket profiles.'],
 swayjoint:['Lower ball joint',o=>['SwayFootR','SwayPinR','SwayLinkR'].includes(o.key),'The saved shock pin is centered on the lower pocket. Nominal radial difference 0.25 mm. No retention or articulation test.'],
 swaysocket:['Articulated socket',o=>o.key==='SwayFootR','19.5 mm spherical cavity and two flared lips. Pocket geometry needs a section through a physical bushing.'],
 swaymount:['Early sway bar mount',o=>o.group==='Sway supports'&&o.key.endsWith('R'),'Separate stepped bracket, reinforcement, rubber block, saddle and M8 hardware. A 1 mm space represents the unknown floor interface.'],
 swayplates:['Early sway bar plates',o=>['SwayBaseR','SwayPatchR'].includes(o.key),'Through 1974. The five-hole plate and captured nut envelopes follow a reproduction kit. No weld locations confirmed.'],
 swaystrap:['Sway bar clamp and bush',o=>['SwayBlockR','SwayBowR'].includes(o.key),'Split D-shaped bush with two edge flanges and a formed two-bolt strap. Explode to separate the parts.'],
 rearhardware:['Rear suspension hardware',hardwarePart,'Bench study from PET 501-00 and 502-00. Two shared service pins and four locking nuts. Use Explode to inspect inserts and thread detail.'],
 shockpin:['Lower shock pin and hardware',o=>o.group==='Lower shock hardware'&&o.key.endsWith('R'),'Ball-ended service part shared with the stabilizer. The plain head in the damper illustration is unresolved. No installed position assumed.'],
 pinball:['Ball-ended bearing pin',o=>o.key==='ShockPinR','M18 × 1.5 thread. Photo-scaled journal, two flange flats, tapered neck and cropped ball. Verify against a physical pin.'],
 shocknut:['Shock nut and lock ring',o=>['ShockLockR','ShockNutR'].includes(o.key),'B18 split ring shown free. Nut and washer dimensions use DIN comparators.'],
 pivotlocks:['Pivot nuts and washers',o=>o.group==='Pivot hardware','Four M14 × 1.5 nuts with separate insert studies and two A15 washers. The original locking construction needs confirmation.'],
 pivotnut:['Pivot locking nut',o=>['PivotNut1R','PivotRing1R'].includes(o.key),'Explode to inspect the captive insert. This DIN 985 comparison is 2 mm taller than the exposed outer stud.'],
 rearmodule:['Rear suspension and wheelhouses',rearModule,'Paired static trial. Explode a rear corner or select the outer mount hardware. Some body and suspension positions remain estimates.'],
 outerstack:['Outer mount · right',o=>outerStack(o)&&o.key.endsWith('R'),'Three M10 × 55 full-thread comparison screws with seated split washers, a stepped plate and a 3 mm shim. Thread length needs measurement.'],
 outerleft:['Outer mount · left',o=>outerStack(o)&&o.key.endsWith('L'),'Right-hand threads on both sides. These hardware dimensions are a fit study. The car has not been measured.'],
 outerbolt:['Outer mount screw and washer',o=>['OCBolt1R','OCLock1R'].includes(o.key),'DIN 933 comparator with a 17 mm head. The earlier partially threaded sample cannot engage the existing short mounting bosses.'],
 pumpclear:['Fuel pump and inner console',o=>['OCInnerR','PumpCan','PumpBand1','PumpBand2','StrapScrew1','StrapSquare1','StrapScrew2','StrapSquare2','PumpHead','PumpPlug'].includes(o.key),'The front cheek follows the CAD pump envelope. Verify the stamping and strength on an original console.'],
 axlepivots:['Right rear pivot assembly',o=>pivotAssembly(o)&&o.key.endsWith('R'),'Trial 26 mm studs with M14 × 1.5 locknuts. Static fit only. FreeCAD includes both arms and the body study. STEP contains the 14 pivot parts.'],
 axlepivotleft:['Left rear pivot assembly',o=>pivotAssembly(o)&&o.key.endsWith('L'),'Same trial shoulder spacing and right-hand threads. Check lengths and washer position on an original shaft.'],
 axleinner:['Inner pivot hardware',o=>pivotFitPart(o)&&o.key.endsWith('InR'),'A15 washer inboard. The 26 mm trial stud projects 5.5 mm past the nut with the 4 mm boss in place. Explode to see the insert.'],
 axleouter:['Outer pivot hardware',o=>pivotFitPart(o)&&o.key.endsWith('OutR'),'The 9 mm carrier occupies the space between shoulder and nut. The trial tip projects 3 mm past the nut.'],
 pivotthreads:['Rear pivot threads',o=>o.key==='APEndOutR'||o.key==='APNutOutR'||o.key==='APRingOutR'||o.key==='TALinkR','Compare the unverified carrier thickness with the M14 × 1.5 trial. The insert shows a displaced bore. No torque or locking behavior is simulated.'],
 mountcheck:['Right rear mount study',o=>(mountStudy(o)||trailingPart(o))&&o.key.endsWith('R'),'Static comparison. The arm stays fixed. The revised rail, pivot and outer seats use estimated dimensions. STEP includes both sides and example shims.'],
 mountleft:['Left rear mount study',o=>(mountStudy(o)||trailingPart(o))&&o.key.endsWith('L'),'Check the mirrored mock-up. Both sides need independent body measurements before alignment.'],
 mountprofile:['Revised rail section',o=>['TAInnerR','TAOuterR','TATubeR','JigR06R'].includes(o.key),'Inspect the lower rise above the arm. Compare with Rail and arm conflict. The gap is for this single pose only.'],
 mountpad:['Three outer seats',o=>['JigR08R','JigShimR','TAPlateR','TALinkR'].includes(o.key),'Explode to separate the clamping plate, carrier, 3 mm shim and three pilot collars. The 846 mm factory check still needs a floor bead survey.'],
 mountboss:['Inner pivot boss',o=>['JigR07R','TAEndInR','TABushInR','TATubeR','TAShaftR'].includes(o.key),'Shallow boss trial. Check stud projection and washer thickness on an original arm. Thread engagement is unverified.'],
 mountpair:['Rear mount pair',mountStudy,'Body alternatives and two example shims. Excluded from the complete car pending fixture measurements.'],
 arms:['Right trailing arm',o=>(trailingPart(o)||wheelEnd(o))&&o.key.endsWith('R'),'PET 501-00 · Two formed halves, pivot and wheel end. Static trial only. The console pattern does not match. STEP covers both arms without the wheel ends.'],
 armleft:['Left trailing arm',o=>(trailingPart(o)||wheelEnd(o))&&o.key.endsWith('L'),'Mirrored arm study with its left bearing carrier. Verify the line brackets on a 1974 arm. STEP covers the arm additions only.'],
 armbox:['Trailing arm box sections',o=>o.group==='Arm structure'&&o.key.endsWith('R'),'Explode to open the two pressings and inspect the three sleeves. Shell gauge, seam and shock mount position are estimates.'],
 armpivot:['Trailing arm pivot',armPivot,'Hollow shaft, separate end plugs and flanged rubber bushings. The thread envelopes represent M14 × 1.5 ends. The inner stud does not project beyond the trial boss.'],
 armend:['Pivot bush and end plug',o=>['TABushOutR','TAEndOutR'].includes(o.key),'Outboard detail. The flange faces away from the tube. Rubber compression and the shaft weld remain unverified.'],
 armbracket:['Outer mount and plate',armMount,'Three slots with a joggled pressure plate. The hole centres follow one interpretation of the camber shim.'],
 armrail:['Rail and arm conflict',o=>['TAInnerR','TAOuterR','TATubeR','FitR06R'].includes(o.key),'The rising rail crosses both pressings at the current trial pivot. Inspect from below. This position is unsuitable for a suspension travel study.'],
 armfit:['Pivot and console conflict',o=>armPivot(o)||armMount(o)||['FitR07R','FitR08R'].includes(o.key),'Diagnostic overlay. The inner axis is shared. The outer bracket intersects the console and its slots cannot cover the three pilots. No travel is implied.'],
 wheelends:['Rear bearing carrier · left',o=>wheelEnd(o)&&o.key.endsWith('L'),'Partial trailing arm with retainer and four M8 fasteners. Explode to inspect the shoulder and blind holes. Casting and plate dimensions are estimates.'],
 endright:['Rear bearing carrier · right',o=>wheelEnd(o)&&o.key.endsWith('R'),'Right wheel end only. See Right trailing arm for the separate box and pivot study.'],
 endplate:['Bearing retainer plate',o=>o.key==='WEPlateL','914 331 213 00 · Drawn rim and centre return. The 65 mm square pattern is an image estimate.'],
 endbolt:['Bearing screw and ring',o=>['WEFix1L','WERing1L'].includes(o.key),'M8 × 15 screw with 1.25 mm lead and a compressed B8 ring. Female thread omitted.'],
 endstack:['Bearing carrier and hub',endStack,'Upright wheel datum. Explode to inspect the bearing, retainer and splined hub. FreeCAD includes the disc. STEP covers the carrier kits.'],
 enddisc:['Carrier and rear rotor',o=>endStack(o)||o.key==='RearDiscL','Static comparison with the 72.5 mm rotor. Inspect the mounting ears from inboard. The caliper position is unverified. STEP covers the carrier kits.'],
 shimkit:['Rear alignment hardware',kitPart,'PET 501-00 · 2, 3 and 4 mm shim alternatives with three fastener sets per side. Bench layout only. The console pattern needs measurement.'],
 camshims:['Camber shim profiles',o=>o.group==='Camber shims','Left to right, 2, 3 and 4 mm. Only the stock thicknesses are confirmed. See the evidence notes for the photo scale and open slots.'],
 cambolt:['M10 mounting bolt',o=>['CamBoltR2','CamLockR2'].includes(o.key),'M10 × 55. Explode to slide the free split washer off the screw. Head, thread and washer use dimensional comparators.'],
 camplug:['Trailing arm stopper',o=>o.key==='CamPlugR2','PET 501-00 item 4. The flange is photo-scaled. The underside and retention lip are inferred.'],
 strut:['Rear spring and mounts',strutPart,'One unloaded 471 mm spring with both seats, buffer and upper mounting hardware. The damper and trailing arm are absent. Explode to separate the parts.'],
 struthead:['Rear spring upper stack',o=>o.group==='Rear damper mount','Explode to see the threaded sleeve, two rubber rings, formed washers and cover. The gap between the rings takes the tower sheet.'],
 strutseat:['Rear spring seats',o=>['StrutHat','StrutCoil','StrutCup'].includes(o.key),'Free spring with ground ends, ten active turns and two dished seats. The lower plate represents the Boge version.'],
 strutbearing:['Rear shock tower fit',o=>o.group==='Rear damper mount'||o.key==='R12R','The two articulated rings seat against the modeled right tower. The tower is a reference outside the download. Hide it to inspect the underside.'],
 tubfit:['Cabin and mounted drivetrain',tubFit,'813 parts in FreeCAD. Both seat frames move forward 135 mm with their hinges. The STEP file contains the 11 revised parts. Static study only.'],
 tubcar:['Cabin trial in complete car',o=>tubFit(o)||(o.base&&!cabinOmit.has(o.key)),'Revised cabin and drivetrain in the retained body. The comparison car includes surrounding parts outside the study downloads.'],
 tubpan:['Floor and seat supports',o=>tubBody(o)||o.group==='Seat runners'||/^C1[3-7][LR][IO]$/.test(o.key),'Inspect the pressed floor, four hinge stacks, returned runners and bridge over the tunnel. The front pedal area stays fixed.'],
 tubseat:['Driver seat to firewall',o=>tubFit(o)&&((['Seats','Seat runners'].includes(o.group)&&o.key.endsWith('L'))||/^C1[3-7]L[IO]$/.test(o.key)||['TubC01','TubC02','TubC04','TubC05','RegUpper','GAAirInlet','GAAirOutlet'].includes(o.key)),'Side view at one rail setting. The shoulder clearance to the bare wall excludes trim and does not establish adjustment travel.'],
 tubports:['Tunnel and firewall ports',o=>['TubC03','TubC05','TubClutchTube','TubThrottleTube','TubeSupport1','TubeSupport2','TubeSupport3','C11','C12','SelectorRod','ShiftHousing'].includes(o.key),'The pressed return meets the tunnel end and pan. The three ports follow existing centerlines. The actual bushings, boots and linkage need measurement.'],
 tubsides:['Longitudinals and rear wheels',o=>/^(Tub[CR]06|C07|C08|C09|C10|R07|R08|RegSeat|RubberR|SportR)[LR]$/.test(o.key),'The rise moves inboard below the door post. Check the recessed web at the rear tire. The 1 mm lateral margin at rest needs physical verification.'],
 tubparts:['Revised cabin parts',tubStudy,'The 11 STEP solids. Compare the formed tunnel end and the firewall pocket with the rear floor.'],
 mounted:['Mounted drivetrain study',mounted,'Axle-aligned trial with revised carrier pockets and both rear hangers. The cabin still conflicts. FreeCAD includes 705 parts. STEP includes the 43 revised parts.'],
 datums:['Revised mounting parts',registered,'The new rail rise and raked firewall are estimates. The carrier moves forward 123 mm while the engine stays on the axle datum.'],
 mountcompare:['Carrier position comparison',o=>o.group==='Registered carrier'||o.group==='Registered crankcase'||['GAFilterCan','GAFilterHead','GAAirOutlet'].includes(o.key),'Start at the revised position. Slide the carrier back to the old station to see the plate offset. This changes location only.'],
 casepads:['Right crankcase mount',o=>o.key==='RegCaseR'||/^Reg(Bracket|CaseBolt[12]|Upper|Lower|Spring|Rubber)R$/.test(o.key),'Explode to see the two M8 mounting bores, upright plate and gusset. Bore positions and thread engagement need measurement.'],
 datumbody:['Carrier and hanger locations',o=>(registered(o)&&o.group!=='Registered crankcase')||rearMount(o),'The revised rail transitions keep the rear console stations fixed. The hanger locations follow the revised fork and need a chassis survey.'],
 datumwall:['Cabin fit conflicts',o=>['RegUpper','RegWall','C03','C12','SeatShellL','SeatShellR','GAAirOutlet','GAAirInlet','GAFanPulley'].includes(o.key),'The trial firewall clears the fan but intersects the original seats and tunnel. The cabin parts shown for comparison are outside the mounting downloads.'],
 transmount:['Rear transmission mounts',rearMount,'Trial rear cover, both rubber mounts and the underfloor reinforcement. Explode to inspect the through bolts and folded pockets.'],
 transend:['Right transmission hanger',o=>rearMount(o)&&o.key.endsWith('R'),'M12 through bolt and two M8 flange fixings. Explode to see both seats, the steel sleeve and the four rubber reliefs.'],
 transcore:['Bonded transmission mount',o=>/^Hang(Shell|Tube|Rubber)R$/.test(o.key),'Three details of one catalog assembly. Rolled flange, rubber core and sleeve proportions need measurement.'],
 fork:['Rear cover and fork slots',o=>o.key==='ForkCover','Trial replacement for TailCase. The slots open toward the engine. Their centers come from an earlier factory section.'],
 tailfit:['Fork contact trial',o=>rearMount(o)&&o.key!=='HangChannel','Slide the cover aft with the hangers fixed. The area is the modeled contact between the right fork and the washer under it.'],
 tailfloor:['Gearbox under rear trunk',o=>rearMount(o)||['R02','R05','GearPlate','GearCase','DriveFlangeR','DriveFlangeL'].includes(o.key),'Slide the gearbox aft. The fork leaves both mounts and the cover intersects the heat shield. Downloads include the rear support study only.'],
 carrier:['Side-shift engine support',o=>support(o)&&o.key!=='MountWall','1973-on bar, rubber isolators, solid outer bases and trial pockets. Explode to inspect the mounting stacks.'],
 bar:['Engine carrier bar',o=>o.key==='MountBar','The larger opening on the driver side provides a path for the shift linkage. Span and section sizes require measurement.'],
 isolators:['Engine support plates',byGroup('Engine isolators'),'Separate the handed brackets, two bonded mounts, clamp nuts and four M8 case bolts.'],
 outermount:['Right carrier pocket',o=>o.group==='Carrier ends'&&o.key.endsWith('R'),'The comparison pocket has 8.7 mm holes for the M8 screws. Original master bores are 7 mm.'],
 lowerwall:['Lower firewall · trial',o=>o.key==='MountWall','Second tunnel step and pressed port seats from a repair panel. The panel remains on the original floor datum.'],
 wallfit:['Fan clearance trial',o=>support(o)||airPart(o)||['GACaseL','GACaseR','C12','R01'].includes(o.key),'Slide the crankcase and fan aft to compare mount positions. Gap is axial at Y +110, Z 216 mm. Negative means penetration.'],
 mountfit:['Drivetrain position trial',o=>support(o)||movingUnit(o)||o.group==='Half-shafts'||['C12','R01','R05','R02'].includes(o.key),'Slide the engine and transaxle aft. The support plates meet at full travel, but the CV joints lose alignment. Downloads include only the carrier study.'],
 cooling:['GA air cooling · study',airPart,'Trial assembly at the crank nose. It intersects the body. Explode to separate the two castings, impeller, flaps and tins.'],
 airfit:['Cooling on GA engine',o=>airPart(o)||gaPart(o),'Static trial on the 365-piece engine. Explode to lift off the cooling parts. Downloads contain the cooling study only.'],
 airspace:['Firewall conflict',o=>airPart(o)||['C03','C05','C12','R01'].includes(o.key),'The fan crosses the firewall and the housing reaches the tunnel. Explode to move the body panels forward for inspection. Downloads contain the cooling study only.'],
 fan:['Fan and pulley',byGroup('GA impeller'),'Four tie bosses and 44 blades. Explode to inspect the crank hub, drive groove and three M8 fasteners. The impeller part number needs confirmation.'],
 housing:['Split fan housing',byGroup('GA fan housing'),'Inspect the two bank outlets, timing opening, cast ribs and eight recessed fasteners.'],
 flaps:['Cooling flaps',o=>['GA thermostat','GA air flaps'].includes(o.group),'Cold pose. Follow the cable from the bellows around the guide roller to the lever on the cross shaft. Travel is unverified.'],
 thermostat:['Thermostat and roller',byGroup('GA thermostat'),'35 mm bellows and a 469 mm cable path. The fixing points need measurement on a GA case.'],
 tin:['GA cylinder tins',byGroup('GA cylinder tins'),'Inspect the raised mouths, reinforcement beads, plug openings and scalloped intake cutouts. Left cover is the early GA study.'],
 cooler:['Oil cooler · bench',o=>o.group==='GA cooler','Detached cooler. The trial position crosses the firewall. Explode for the fin sheets, shroud, plates and oil seals. Downloads here contain the cooler only.'],
 oilfit:['Crankcase underside',o=>oilPart(o)||o.group==='GA crankcase','Inspect the service openings and pressure valves. Explode to move the oil components away from the case.'],
 oilpump:['Oil pump',o=>o.group==='GA oil pump','Inner cover and four M6 fasteners face the cam. Explode to expose the drive tang and idler. Tooth form and centres are estimated.'],
 pumppair:['Oil pump gears',o=>/^GAPump(Drive|Pin|Idler)$/.test(o.key),'Nine teeth per gear and 24 mm faces. Static study. No running mesh, wear or pressure calculation.'],
 oilfilter:['Oil filter and console',o=>o.group==='GA oil filter','OC 28 replacement envelope. Explode to inspect the baseplate, seal and two-stud flange. Filter media omitted.'],
 strainer:['Strainer and drain',o=>o.group==='GA strainer','Explode to see both gaskets, the pickup collar, the formed lid and the separate drain plug. Gauze shown as a thin skin.'],
 sender:['Temperature sender',o=>o.group==='GA temperature sender','Two-bolt sender plate, angled probe, spade contact and wind cover. The cable and its support clips are omitted.'],
 pressure:['Oil pressure valves',o=>o.group==='GA oil pressure','Slotted primary plug and twelve-point secondary plug. Spring geometry shows a trial installed length only.'],
 timing:['Cam to valves',o=>camPart(o)||pushPart(o)||armPart(o)||valvePart(o),'Static inspection pose with the castings removed. The lobe shapes and angles are provisional. No valve timing is implied.'],
 camshaft:['Camshaft and bearings',camPart,'Four lobes, six split bearing halves, riveted wheel and crank pinion. Explode to inspect the oil grooves.'],
 camgears:['Cam drive gears',o=>/^GA(CamGear|CamFast|TimingPinion)/.test(o.key),'Approximate 56 and 28 tooth pair. Tooth form, backlash, grade and indexing need measurement.'],
 pushrods:['Pushrods and tubes',pushPart,'Eight hollow rods, lifters and tapered tubes. Explode to separate the two sizes of seal.'],
 follower:['Single pushrod',o=>pushPart(o)&&o.key.endsWith('IAR'),'Explode to lift the rod clear of the tube and separate the two seals and mechanical lifter.'],
 rockerarms:['Rocker arms and shafts',o=>armPart(o)&&o.key.endsWith('L'),'Left bank. Inspect the socket, slotted adjuster, spring and two mounting blocks on each shaft.'],
 rockerfit:['Installed rocker arms',o=>o.key==='GAHeadL'||(valvePart(o)||armPart(o))&&o.key.endsWith('L'),'Left head with its cover removed. Explode to lift the rocker assemblies away from the valve tips.'],
 valves:['Valves and springs',o=>o.key==='GAHeadR'||valvePart(o)&&o.key.endsWith('R'),'Right head with the cover removed. Explode the two intake and two exhaust assemblies to see the guides, coil ends and retainers.'],
 chambers:['Combustion chambers',o=>o.key==='GAHeadR'||/^GAInsert[IE][AB]R$/.test(o.key),'Look through the seats into the intake and exhaust passages. The insert sizes and port shapes need measurement.'],
 intake:['Intake valve',o=>valvePart(o)&&o.key.endsWith('IAR'),'42 mm head, 8 mm stem. Explode to inspect the three lock grooves, split keepers and guide.'],
 exhaust:['Exhaust valve',o=>valvePart(o)&&o.key.endsWith('EAR'),'36 mm head, 9 mm stem. Reference profile only. Guide fit and spring preload are unverified.'],
 locks:['Spring retainer',o=>/^GA(Retainer|Lock1|Lock2|Spring)IAR$/.test(o.key),'Two tapered keeper halves, recessed retainer and a spring with ground ends. Explode to see the keeper ribs.'],
 gahead:['Three-stud cylinder head',o=>o.key==='GAHeadR','View from the cylinder registers. Reverse to inspect the rocker gallery and pushrod openings. Port shapes are estimates.'],
 gabank:['Head and barrels',o=>['GA cylinder hardware','GA cylinders','GA heads','GA valve gear'].includes(o.group)&&o.key.endsWith('R'),'Right bank. Explode to see the upper and lower stud lengths and the cork gasket under the pressed cover.'],
 flywheel:['Flywheel and clutch',o=>o.group==='Clutch'||/^GA(Fly|LockPlate|Pilot)/.test(o.key),'215 mm clutch, starter rim, five flywheel bolts and pilot bearing. No end float or release travel validation.'],
 drivetrain:['Drivetrain',drivePart,'Clutch to rear hubs. Choose Engine to rear hubs for the GA engine. Internal gearing and operating linkages remain open.'],
 transaxle:['Side-shift transaxle',gearbox,'Clutch bell, ribbed case, intermediate plate and rear cover. Explode to inspect the driver-side selector and the output flanges.'],
 diff:['Differential and outputs',o=>o.group==='Gearbox outputs'||o.key.startsWith('Diff'),'Open carrier, cross pin, side cover, flanges and seals. Ring and pinion gears are omitted.'],
 clutch:['Clutch and input shaft',o=>o.group==='Clutch','215 mm disc, 24-tooth input end, facings, cover, diaphragm, pressure ring and release assembly.'],
 shaft:['Left drive axle',o=>drivePart(o)&&o.key.endsWith('L')&&(o.group==='Half-shafts'||o.key==='RearStubL'||o.key==='DriveFlangeL'),'Two ball joints on a double-ended shaft. Flange spacing and spline profiles are estimates.'],
 cvjoint:['Outer CV joint',o=>o.key.startsWith('CV')&&o.key.endsWith('OutL'),'Explode to separate the six balls, cage, splined star, boot and its fasteners.'],
 cvcore:['CV joint internals',o=>/^CV(Star|Cage|Ball[1-6])OutL$/.test(o.key),'Six balls in a windowed cage around a 33-spline star. Track geometry is provisional.'],
 rearhub:['Rear hub and stub axle',o=>rearHub(o)&&o.key.endsWith('L'),'Four-lug hub, 37-spline stub and a double-row wheel bearing. Inspect the castle nut and straight cotter pin.'],
 rearfit:['Rear hub and brake disc',o=>(rearHub(o)&&o.key.endsWith('L'))||o.key==='RearDiscL'||o.key.startsWith('RetainerL')||/^Lug[1-4]RL$/.test(o.key),'Wheel fasteners and disc screws align with the rear hub. Choose Carrier and rear rotor to inspect the bearing seat and retainer.'],
 rearbearing:['Rear wheel bearing',o=>o.group==='Rear wheel bearings'&&o.key.endsWith('L'),'42 × 75 × 37 mm envelope. Explode to inspect the two races and seals. Internal ball sizes and counts are estimates.'],
 caliper:['Left front caliper',o=>cornerBrake(o)&&!plate(o),'Late fixed caliper with opposed 42 mm pistons. Explode to see the pads, seals and retaining pins.'],
 discfit:['Left front brake',o=>cornerBrake(o)||o.key==='FrontDiscL','Inspect the caliper, integral hub and disc, splash plate and fasteners. Static fit only.'],
 splash:['Brake splash plate',o=>cornerBrake(o)&&plate(o),'The pressed shield has a caliper opening and three attachment points. The profiles and offsets are estimates.'],
 pivots:['Left wishbone and bushings',o=>['WishboneL','ArmClampL','FrontPivotBushL','RearPivotBushL','TorsionL','AdjustL'].includes(o.key),'Separate the two rubber bushings from the pivot tube. Their reference number belongs to the complete wishbone.'],
 frontaxle:['Front axle and steering',o=>axlePart(o)||frontHub(o)||o.group==='Front calipers and shields','Both front corners, torsion bars, steering gear and column in the straight-ahead position. Suspension travel is unverified.'],
 suspension:['Front suspension',byGroup('Front suspension'),'Inspect the crossmember, wishbones and torsion bars. Explode to pull the bars out of the pivot tubes.'],
 spindle:['Left spindle and hub',o=>o.key.endsWith('L')&&(frontHub(o)||o.group==='Front suspension'&&!/^(Wishbone|ArmClamp|Torsion|Adjust|FrontPivot|RearPivot)/.test(o.key)),'The spindle belongs to the strut forging. Explode to inspect its two bearing journals and keyed thrust washer.'],
 steering:['Wheel to tie rods',o=>o.group.startsWith('Steering '),'Follow the two universal joints from the steering wheel to the manual rack. Static study only.'],
 rack:['Rack and tie rods',byGroup('Steering rack'),'Inspect the flexible gaiters, fork pivots and outer tie rod ends. Internal gearing and adjustment are unverified.'],
 column:['Steering column',byGroup('Steering column'),'US left-hand drive. Inspect the column tube, bracket, switch stalks, intermediate shaft and flexible disc.'],
 handwheel:['Steering wheel and controls',o=>o.group==='Steering column'&&!/^(Cardan|Intermediate|LowerShaft|ColumnBoot|ColumnBearing|Coupling)/.test(o.key),'Explode the four-spoke wheel, horn pad, switches and column tube. No verified part number for the horn pad.'],
 universal:['Lower universal joint',o=>o.key.startsWith('CardanLower'),'Explode to separate both yokes from the spider. All three share one catalog number.'],
 columnfit:['Column in the body',o=>o.group==='Steering column'||['F01','U18','Rack','G01','U04'].includes(o.key),'Inspect the intermediate shaft through the bulkhead and the new rack shelf opening. Hide the glass to look down.'],
 rockers:['Rocker covers',o=>/^B11[LR]$/.test(o.key),'Two removable covers. Rotate underneath to see the drainage scallops, narrow rear return and three lower screw holes.'],
 leftsill:['Left longitudinal and cover',o=>sill(o)&&o.key.endsWith('L'),'Explode to lift the rivets, separate the cap and pull the rocker away from the left longitudinal.'],
 rightsill:['Right longitudinal and cover',o=>sill(o)&&o.key.endsWith('R'),'Inspect the right-hand return and jack opening. The receiver location follows the existing shell.'],
 jackpoint:['Jack receiver and cap',o=>['C08L','C09L','B12L'].includes(o.key),'Left receiver, reinforcement and removable cap. No load or lifting validation.'],
 sillend:['Rocker end fasteners',o=>/^Sill(Clip|Spacer|SmallFlat|Tapping)1L$/.test(o.key),'Left front fasteners. Explode for the speed nut, distance piece, washer and 4.2 × 19 screw. Body tab omitted.'],
 sillbase:['Lower rocker fasteners',o=>/^Sill(LargeFlat|Tooth|Lower)1L$/.test(o.key),'Left lower mount. Separate the M6 screw, internal tooth lock washer and flat washer. Threads omitted.'],
 sillpin:['Rocker expansion rivet',o=>/^Sill(Rivet|Drive)1L$/.test(o.key),'One of six upper rivets per side. Explode to inspect the drive pin and four split legs.'],
 hatch:['Engine access lid',o=>hatchKeys.has(o.key),'Explode to lift the seven letters and mesh. The two narrow outer panels stay on the car when the lid opens.'],
 hatchunder:['Lid underside',o=>hatchKeys.has(o.key)&&!/^B(19|20|16|17|18)/.test(o.key),'Tray and fixed corners removed. Inspect the louvres, five openings, hinge plates and crossed spring bars.'],
 rain:['Rain tray and drains',o=>/^B(19|20)/.test(o.key),'Follow the pressed channels to the outlet fittings. The hoses and their routes remain unverified.'],
 rearbumper:['Rear bumper',o=>rearBumper.has(o.key),'1974 US chrome shell with two rubber guards and a left tow plug. Explode to see the plate recess and studs.'],
 bumperback:['Rear bumper inside',o=>rearBumper.has(o.key),'Look behind the shell at the mounting bridges, plate slots, return lips and guard hardware.'],
 cowl:['Cowl and air intake',o=>o.key==='U01'||o.key==='U02','Orbit underneath to inspect the hood gutter, folded rear wall, intake trough and twin drains.'],
 cowlfit:['Cowl and glass fit',o=>cowlKeys.has(o.key),'Inspect the transition from the hood to the glass. Hide the windshield to see the curved ledge. The 6.2 mm seal depth is provisional.'],
 windshield:['Windshield and trim',o=>windshieldKeys.has(o.key),'Orbit to compare the wrap at the cowl and header. Select the glass to see the surface without transparency.'],
 surround:['Windshield surround',o=>surroundKeys.has(o.key),'Body-color frame, bright reveal and main seal. Explode to separate the glass, ledge, rubber and two retaining rails.'],
 post:['Left windshield corner',o=>cornerFit.has(o.key),'Inspect the turn from the A-post to the header. Hide the roof or main seal to inspect the return. Section sizes are provisional.'],
 glassfit:['Installed windshield',o=>screenFit.has(o.key),'Inspect the lower bow above the wipers and the transitions into both pillars. The bond depth and rake still need measurement.'],
 driver:['Driver seat',driver,'Explode to lift five upholstered covers and their foam pads from the one-piece fiberglass shell.'],
 shell:['Fiberglass seat shell',o=>o.key==='SeatShellL','Continuous molded base, raised sides, back and headrest support. Hidden surfaces are estimated from photos and scan sections.'],
 padding:['Seat shell and foam',o=>driver(o)&&(o.key==='SeatShellL'||o.key.endsWith('FoamL')),'Five foam pieces follow the same molded shell. The removable cushion has its own foam core.'],
 trimseat:['Seat covers',o=>driver(o)&&!o.key.endsWith('FoamL')&&o.key!=='SeatShellL','Separate cover panels with wrapped edges. Thickness and seams are estimates.'],
 dashboard:['Dashboard',dashboard,'1974 US left-hand drive. Explode the upper pad, instrument pack, glovebox and separate controls.'],
 instruments:['Instrument cluster',byGroup('Instruments'),'100 / 115 / 100 mm case diameters. The lenses, bezels and mounting rings separate from the cases. Dial graphics are illustrative.'],
 dashpanel:['Panel and controls',o=>['Dashboard','Dash controls'].includes(o.group),'Hide the top pad to see the folded carrier, ventilation outlets and service openings.'],
 lower:['Floor and controls',o=>footControls(o)||tracks(o)||tunnelSet(o)||o.group==='Parking brake'||['C01','C02'].includes(o.key),'Floorboards, controls, runners and rear hinges. The seat shells are hidden to expose the tracks.'],
 pedals:['Pedal cluster and board',o=>footControls(o)&&o.key!=='FootBlock','View from the driver seat. Explode to separate the pads, stop, shaft, bushes and organ pedal.'],
 boards:['Both footboards',footControls,'Driver board with a clutch stop and a separate passenger footrest.'],
 shifter:['Side-shift lever',o=>o.group==='Gearshift'&&!/^(ClutchTube|ThrottleTube|TubeSupport|SelectorRod)/.test(o.key),'Three fixing screws, lever guide, boot, pivot and selector fork. Explode to see the joint.'],
 tunnel:['Tunnel and linkage',tunnelSet,'Use Hide on C03 to see the selector rod and cable tubes below the shifter.'],
 handbrake:['Parking brake assembly',o=>o.group==='Parking brake','Fixed lever on the driver side with separate grip, push rod, pivot bushes and sector.'],
 runners:['Seat rails and hinges',tracks,'Paired channels on each side, tilt hardware and the floor crossmember. Travel and latch engagement are unverified.'],
 release:['Inside door release',o=>/^Release.*L$/.test(o.key),'Driver release. Explode to see the shared vertical pivot, recessed cup and two fluted paddles.'],
 grab:['Passenger pull and pocket',o=>['DoorPullR','PassengerBinR'].includes(o.key),'Padded armrest with a rising grip and a separate storage pocket.'],
 winder:['Manual window crank',o=>/^(G33|G34|WinderKnob|WinderScrew)L$/.test(o.key),'Crank arm, rosette, spinner and retaining screw at the driver spindle.'],
 doorleft:['Driver door trim',o=>doorSet(o,'L'),'Driver side with lidded map pocket. Explode the backing, covering and release from the existing crank.'],
 doorright:['Passenger door trim',o=>doorSet(o,'R'),'Passenger side with rising door pull, arm pad and sloped pocket.'],
 cockpit:['Cabin fittings',o=>dashboard(o)||driverControls.has(o.key)||doorSet(o,'L')||doorSet(o,'R'),'Dashboard, wheel, column and door furniture in their installed positions. See Open cabin for the seats and body.'],
 interior:['Open cabin',o=>o.base&&!gaPart(o)&&!drivePart(o)&&!roofKeys.has(o.key)&&(!glass(o)||dialLens(o))&&!brakes(o)&&!['Road wheels','Steering rack','Front suspension'].includes(o.group),'Both seats shown with the removable roof and glass lifted out. Seat positions are estimates from the hinges and rails.'],
 wheel:['Front wheel and hub',o=>o.group==='Road wheels'&&o.key.endsWith('FL')||brakes(o)&&o.group.startsWith('Front')&&o.key.endsWith('L'),'Explode to inspect the steel rim, tire, caliper, shield, rotor and bearings.'],
 running:['Wheels and brakes',o=>brakes(o)||o.group==='Road wheels','Four wheel assemblies at nominal track widths. Ride height and chassis clearance are unverified.'],
 signal:['US signal lens',o=>o.key==='L15L','The amber lens has a shallow crown, two screw pockets and internal flutes. Orbit to check the profile.'],
 targa:['Removable targa top',o=>roofKeys.has(o.key),'Nine pieces. Orbit to see the rolled side edges. Explode separates the panel, lining, channels and seals.'],
 roofunder:['Targa underside',o=>roofKeys.has(o.key),'Inspect the two cross rails and four latch pads. The catches and screws are still missing.'],
 roofline:['Installed targa top',o=>fittedRoof.has(o.key),'Compare the top to the windshield, side glass and targa bar. Seal compression and fit are unverified.'],
 trunk:['Rear fenders and trunk',o=>trunkKeys.has(o.key),'Orbit to inspect the sweep into the rear lamps. Use Plan to follow the widening lid seam.'],
 quarters:['Both rear fenders',o=>['E02L','E02R'].includes(o.key),'Inspect the rolled wheel openings, handle recesses and taillight cutouts.'],
 deck:['Rear trunk lid',o=>['E08','E09'].includes(o.key),'Choose Underbody to see the frame and latch opening. Use Explode to separate the two pressings.'],
 nose:['Front fenders and hood',o=>noseKeys.has(o.key),'Select Front for the grille and guard spacing, or Plan to inspect the bumper bow.'],
 corner:['Left turn signal detail',o=>noseKeys.has(o.key),'Orbit around the lens to inspect the change in curvature from the hood to the fender and bumper cap.'],
 bumper:['Front bumper',o=>bumperKeys.has(o.key),'Seven pieces. Use Explode to separate the chrome shell, top pad, guards, horn grilles and valance.'],
 wings:['Both front fenders',o=>['E01L','E01R'].includes(o.key),'Select a wing to inspect the rolled arch, indicator aperture, fixing holes and side marker pattern.'],
 body:['Body and fittings',body,'Closed pose with panels, glass, trim and lighting. Choose Front fenders and hood for a closer look.'],
 frontpan:['Front trunk structure',o=>'F01 F02 F02N F03 F04 F05L F05R F06L F06R F07L F07R F08L F08R F09L F09R U18'.split(' ').includes(o.key),'Inspect the divider, lower wheelhouse ledges and headlight pockets. Hide the pan to see the returns.'],
 rearpan:['Rear trunk structure',o=>'R02 R03 R04 R12L R12R R13L R13R'.split(' ').includes(o.key),'Inspect the upper lands and lower floor against each side wall. The outer shock pockets still need a survey.'],
 footwell:['Left footwell and hinge pillar',o=>'F01 C01 F05L U18 C06L C07L U05L C10L'.split(' ').includes(o.key),'View from the cabin. Explode to inspect the curved corner and the folded post foot at the longitudinal.'],
 sillshell:['Left door opening',o=>'U05L U11L C06L C07L C08L C09L C10L C01 C02'.split(' ').includes(o.key),'The feet of both posts turn onto the longitudinal. Inspect the relief at the jack reinforcement.'],
 structure:['Bare structure',o=>!registered(o)&&!trailingPart(o)&&(o.group.includes('structure')||o.group==='Sills'),'Floor, longitudinals, wheelhouses, consoles, pillars and targa structure.'],
 skins:['Curved skins',byGroup('Curved skins'),'Separate photo-based panels in their own reference frame. Interfaces with the body remain unverified.'],
 front:['Front hub and bearings',o=>frontHub(o)&&o.key.endsWith('L'),'One front corner. Use Explode to separate the bearings from the late four-lug disc.'],
 rear:['Rear disc and screws',o=>o.group==='Rear brakes'&&o.key.includes('L'),'One rear corner with two countersunk screws. This disc uses the 72.5 mm Sebro height.'],
 allbrakes:['Four brake assemblies',brakes,'Rotors aligned to the wheel mounting faces. Select a corner for a close inspection.'],
 inner:['Inner bearing',o=>o.group==='Front bearings'&&o.key.startsWith('Inner')&&o.key.endsWith('L'),'L45449 / L45410 · 21 tapered rollers. Scroll to inspect the raceways.'],
 outer:['Outer bearing',o=>o.group==='Front bearings'&&o.key.startsWith('Outer')&&o.key.endsWith('L'),'LM11749 / LM11710 · 14 tapered rollers. The cage is highlighted in gold.'],
 seat:['Driver seat scan',o=>o.key==='Fullseat','Original repository scan in local coordinates. This mesh is a reference only.'],
 foam:['Seat foam scan',o=>o.key==='SeatFoam','Separate seat foam scan. Registration to the seat frame is unknown.'],
 roller:['Trunk roller',byGroup('Stock roller'),'Human reviewed CAD. Rear trunk roller bushing from Printables model 827644. Vehicle fit remains unverified.'],
 rearalt:['Rear disc · 79.5 mm',o=>o.key==='RearAltL','Alternative catalog height for comparison. Verify the actual offset before selection.']
};
for(const n of [38,40])views['seal'+n]=['Seal · '+n+' mm',o=>o.group==='Seal'+n+' option'&&o.key.endsWith('L'),'Competing contact diameter assumptions. Verify the shaft and seal before choosing a profile.'];
catalog.forEach((r,i)=>{r.i=i;r.rgb=[1,3,5].map(j=>parseInt(r.color.slice(j,j+2),16)/255)});
for(const key of new Set(catalog.map(r=>r.group)))if(!['Lower windshield trim','GA cam timing study','GA cable trial','GA inclined rockers','GA revised rocker boxes','GA barrel rockers','GA heat exchanger trial','GA exhaust sections','GA pivot study','GA tube sections','GA retaining wires','GA slotted bearings',...slopeGroups,...gridGroups,'GA service bores','GA shaft fixture',...formedGroups,...bankServiceGroups,...bankGroups,...breatherGroups,...seatingGroups,...ventGroups,...emissionGroups,...sparkGroups,...loopGroups,...controlGroups,'GA air cleaner',...flowGroups,...inletGroups,'GA throttle',jetGroup,regulatorGroup,'Heater branch L','Heater branch R',railGroup,...hangerGroups,...fittingGroups,...connectionGroups,...exhaustGroups,...rearGroups,...detailGroups,...circuitGroups,...serviceGroups,...fuelGroups,...liftGroups,...spareGroups,...bayGroups,'Nose pressing','Nose plugs','Lock saddle','Lock screws','Hinge profile trial','Lower hood lock','Front release cable','Front hood assistance','Hood pressing','Front lid hinges','Front lid latch','Headlamp drains','Front rain gutter','Front lid seal','Front bulkhead seal','Boge dampers','Rear stabilizer','Sway links','Sway supports','Sway pin comparison','Lower shock hardware','Pivot hardware','Koni front inserts','Koni rear dampers','Brake pressure regulator','Brake tunnel line','Front distribution','Rear distribution','Front L brake hose','Front R brake hose','Rear L brake hose','Rear R brake hose','Brake master cylinder','Brake fluid reservoir','Reservoir connecting lines','Handbrake release','Parking brake cables','Rear wheel pressing','Rear brake shield','Rear brake controls','Rear caliper trial','Rear brake hardware','Rear brake comparison','Rear crown fit','Outer mount fit','Rear pivot fit','Rear mount trial','Arm structure','Arm pivot','Arm mounts','Bearing carriers','Bearing retainers','Bearing hardware','Camber shims','Trailing arm fasteners','Body station trial','Rear body trial','Rear wheelhouse trial','Rear spring','Rear damper mount'].includes(key)&&!key.startsWith('Cabin fit ')&&!key.startsWith('Registered ')&&!['Curved skins','Stock roller','Seat scans','GA cooler','Engine carrier','Engine isolators','Carrier ends','Firewall trial','Transmission mounts','Gearbox fork','Rear floor support'].includes(key))views[key]=[key,byGroup(key),'Component group in the review frame. Click a part to identify or isolate it.'];
for(const [k,[name]] of Object.entries(views))G.add(new Option(name,k));
const gl=canvas.getContext('webgl2',{antialias:true,alpha:true,preserveDrawingBuffer:true});
let program,az,el,zoom=1,pan=[0,0],active=[],pick=null,solo=false,hidden=new Set(),seq=0,ready=false;
function problem(e){$('loading').hidden=false;$('loading').textContent='3D unavailable. '+e.message+' · Open the GitHub preview or download the CAD.'}
function init(){program=makeProgram(gl,prints)}
function makeProgram(gl,prints){
 if(!gl)throw Error('WebGL 2 is required.');
 const program=gl.createProgram();
 for(const [type,code] of [[gl.VERTEX_SHADER,`#version 300 es
 layout(location=0) in vec3 p;layout(location=1) in vec3 normal;
 uniform mat3 rot;uniform vec3 off,sc;uniform vec2 pan;out vec3 world,n,local;
 uniform vec3 springAxis;uniform float compression;uniform vec4 joint,lid;uniform mat3 spindle;
 uniform vec4 lipPlane;uniform vec3 delta;
 // Same projected crown as cad/ga/sweep_layout.py. The spine stays rigid.
 float clearance(vec3 v){
  vec3 q=v-vec3(-70.,0.,637.);
  float t=(dot(q,vec3(.82903757,0.,.5591929))-8.)/732.;
  float r=(q.y/677.)*(q.y/677.)*(1.+.235*t);
  float crown=4.+(31.-21.*t+32.*t*(1.-t))*(1.-r)*(1.+.55*r);
  return dot(q,vec3(-.5591929,0.,.82903757))-crown;
 }
 void main(){local=p;
 mat2 tilt=mat2(joint.x,joint.y,-joint.y,joint.x);
 vec3 pos=vec3(p.x,tilt*(p.yz-vec2(0.,216.))+joint.zw+vec2(0.,216.));
 // Preserve the end turns. Shorten the active span in the browser.
 if(compression>0.)pos.y-=sign(p.y)*compression*clamp((abs(p.y)-281.11)/28.38,0.,1.);
 if(compression<0.){
  vec2 axis=vec2(sign(p.y)*springAxis.x,springAxis.y);
  float along=dot(p.yz-vec2(sign(p.y)*210.5,216.+springAxis.z),axis);
  pos.yz+=compression*axis*clamp((along-70.61)/28.38,0.,1.);
 }
 mat2 lift=mat2(lid.x,-lid.y,lid.y,lid.x);
 pos.xz=lift*pos.xz+lid.zw;
 vec3 nn=vec3(normal.x,tilt*normal.yz);
 nn.xz=lift*nn.xz;
 vec3 v=spindle*pos;
 if(dot(lipPlane,vec4(p,1.))<0.)v+=vec3(-.5591929,0.,.82903757)*(clearance(p)-clearance(v+delta));
 world=rot*(v+off);n=rot*spindle*nn;gl_Position=vec4(world*sc+vec3(pan,0.),1.);}`],
 [gl.FRAGMENT_SHADER,`#version 300 es
 precision highp float;in vec3 n,world,local;uniform bool printed,lens,panelLight;uniform int weave;uniform vec4 paper;uniform sampler2D ink;out vec4 frag;uniform vec3 color;uniform bool picking,chrome,topFinish,glazing,amber,screenStudy,installed;
 void main(){if(picking){frag=vec4(color,1.);return;}
 vec3 face=normalize(cross(dFdx(world),dFdy(world)));vec3 v=normalize(n);
 if(dot(face,v)<0.)v=-v;float cosine=dot(face,v);v=normalize(mix(face,v,smoothstep(.94,.999,cosine)));if(v.z<0.)v=-v;
 vec3 r=reflect(vec3(0.,0.,-1.),v);
 float diffuse=.52+.52*max(0.,dot(normalize(vec3(-.5,.65,.7)),v))+.12*v.y;
 if(panelLight)diffuse+=.38*max(0.,dot(normalize(vec3(.38,-.76,.51)),v));
 float high=.27*pow(max(0.,dot(r,normalize(vec3(-.4,.66,.67)))),20.)+.17*pow(max(0.,dot(r,normalize(vec3(.74,.48,-.25)))),12.);
 if(screenStudy){
   // A reflected softbox makes changes of surface normal legible while orbiting.
   float t=r.x+.42*r.y+(installed?.31:.13);
   float strip=exp(-pow(abs(20.*t),2.));
   vec3 sky=mix(vec3(.07,.21,.29),vec3(.30,.53,.62),smoothstep(-.28,.16,t));
   frag=vec4(sky+.32*strip+.35*high,glazing?.56:1.);
   return;
 }
 if(glazing&&lens){frag=vec4(vec3(.63,.75,.85)+high,.038+.16*pow(1.-abs(v.z),3.));return;}
 if(glazing){
   float edge=pow(1.-abs(v.z),3.);
   frag=vec4(mix(color,vec3(.83,.93,.97),.22)+vec3(high*.7),.155+.21*edge);
   return;
 }
 // The pressed vinyl pattern fades smoothly below screen resolution.
 if(weave>0){
   vec2 uv=vec2(weave==1?local.y:local.x,local.z);
   vec2 st=vec2(uv.x+uv.y,uv.x-uv.y)*1.03;
   float visibility=1.-smoothstep(1.4,5.,length(fwidth(st)));
   float textureGain=cos(st.x)*cos(st.y)+.26*cos(2.*st.x);
   diffuse+=visibility*.29*textureGain;
   high*=.62+.45*visibility*textureGain;
 }
 if(printed){
   vec2 uv=(local.yz-paper.xy)/paper.zw;
   vec4 mark=texture(ink,vec2(uv.x,1.-uv.y));
   frag=vec4(mix(color*diffuse+vec3(.26*high),mark.rgb,mark.a),1.);return;
 }
 if(amber)high+=.43*exp(-pow(abs(10.*(r.x-.23*r.y-.27)),2.));
 if(topFinish){
   // Broad reflected light across the dark panel makes the shallow crown legible.
   high=.32*high+.118*exp(-pow(abs(4.3*(r.x+.30*r.y-.19)),2.));
 }
 if(chrome){
   // Directional studio reflection emphasizes the long bow and both returns.
   float t=r.y+.17*r.x+.08;
   float sky=smoothstep(-.14,.14,t);
   vec3 env=mix(vec3(.39,.39,.395),vec3(.80,.86,.91),sky);
   env+=.20*exp(-pow(abs((t+.45)*4.),2.))+.25*exp(-pow(abs((t-.42)*5.),2.));
   env-=.17*exp(-pow(abs(t*8.),2.));
   env+=.19*exp(-pow(abs((r.x+.55)*7.),2.));
   frag=vec4(env*.87+.13*color*diffuse,1.);
 }else frag=vec4(color*diffuse+vec3(high+.13*pow(1.-abs(v.z),3.)),1.);}`]]){
 const s=gl.createShader(type);gl.shaderSource(s,code);gl.compileShader(s);
 if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));gl.attachShader(program,s)}
 gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
 gl.useProgram(program);cabinPrints(gl,prints);gl.enable(gl.DEPTH_TEST);gl.disable(gl.DITHER);return program;
}
async function unpack(o,context=gl){
 const gl=context;
 const compressed=Uint8Array.from(atob(o.payload||chunks[o.i]),s=>s.charCodeAt(0));
 const stream=new Blob([compressed]).stream().pipeThrough(new DecompressionStream('deflate'));
 const data=await new Response(stream).arrayBuffer(),nv=o.count*3;
 const raw=new Uint16Array(data,0,nv),p=new Float32Array(nv),n=new Float32Array(nv);
 const end=nv*2+o.faces*(o.wide?12:6);
 const f=o.wide?new Uint32Array(data.slice(nv*2,end)):new Uint16Array(data,nv*2,3*o.faces);
 if(o.turnHalf)for(let i=0;i<nv;i+=3){raw[i]=65535-raw[i];raw[i+1]=65535-raw[i+1];}
 if(o.turnZ)for(let i=0;i<nv;i+=3){
   const a=raw[i],b=raw[i+1];
   raw[i]=o.turnZ>0?65535-b:b;
   raw[i+1]=o.turnZ>0?a:65535-a;
 }
 for(let i=0;i<nv;i++)p[i]=o.lo[i%3]+raw[i]*o.span[i%3]/65535;
 if(o.smooth){
 const normals=new Int8Array(data,end);
 for(let i=0;i<nv;i++)n[i]=normals[i]/127;
 }else for(let i=0;i<f.length;i+=3){
 const a=3*f[i],b=3*f[i+1],c=3*f[i+2];
 const x=p[b]-p[a],y=p[b+1]-p[a+1],z=p[b+2]-p[a+2],u=p[c]-p[a],v=p[c+1]-p[a+1],w=p[c+2]-p[a+2];
 let nx=y*w-z*v,ny=z*u-x*w,nz=x*v-y*u,d=Math.hypot(nx,ny,nz)||1;
 for(let j=i;j<i+3;j++){let k=3*f[j];n[k]+=nx/Math.sqrt(d);n[k+1]+=ny/Math.sqrt(d);n[k+2]+=nz/Math.sqrt(d)}}
 o.vao=gl.createVertexArray();gl.bindVertexArray(o.vao);
 for(const [i,array] of [p,n].entries()){
 const b=gl.createBuffer();if(o.buffers)o.buffers.push(b);gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,array,gl.STATIC_DRAW);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,0,0)}
 const idx=gl.createBuffer();if(o.buffers)o.buffers.push(idx);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,idx);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,f,gl.STATIC_DRAW);
}
// Keep a single-sample ID buffer separate from the visible, antialiased image.
// Each change invalidates the cache. Pointer movement then reads just one pixel.
let hitBuffer,hitColor,hitDepth,hitWidth,hitHeight,hitValid=false;
function beginPicking(w,h){
 if(!hitBuffer){hitBuffer=gl.createFramebuffer();hitColor=gl.createRenderbuffer();hitDepth=gl.createRenderbuffer()}
 gl.bindFramebuffer(gl.FRAMEBUFFER,hitBuffer);
 if(w===hitWidth&&h===hitHeight)return;
 hitWidth=w;hitHeight=h;hitValid=false;
 for(const [buf,kind,attach] of [[hitColor,gl.RGBA8,gl.COLOR_ATTACHMENT0],[hitDepth,gl.DEPTH_COMPONENT24,gl.DEPTH_ATTACHMENT]]){
   gl.bindRenderbuffer(gl.RENDERBUFFER,buf);gl.renderbufferStorage(gl.RENDERBUFFER,kind,w,h);
   gl.framebufferRenderbuffer(gl.FRAMEBUFFER,attach,gl.RENDERBUFFER,buf)
 }
 if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('Picking buffer incomplete')
}
function readHit(at,w,h){
 const rect=canvas.getBoundingClientRect(),px=new Uint8Array(4);
 const x=Math.floor((at.clientX-rect.left)*w/rect.width),y=h-1-Math.floor((at.clientY-rect.top)*h/rect.height);
 if(x>=0&&x<w&&y>=0&&y<h)gl.readPixels(x,y,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 return catalog[px[0]+256*px[1]-1]||null
}
// Rigid rotations about vehicle X. Translation is relative to the main axis, Z 216.
// The FreeCAD crank starts at front-pair TDC. Cycle zero is #1 firing TDC.
const cyclePhase={AL:0,AR:180,BR:360,BL:540};
function cycleRow(tag,angle){
 const t=(angle-cyclePhase[tag.slice(1)]+720)%720,i=Math.floor(t),u=t-i;
 const table=(rockerMotion()?linkTraces:cycleTraces)[tag.slice(0,2)];
 return table[i].map((v,j)=>v+(table[i+1][j]-v)*u);
}
function cyclePose(o,angle){
 const k=o.key,t=angle*pi/180;
 const turn=(a,y,z,slide=0)=>{
   const c=Math.cos(a),s=Math.sin(a);
   return [c,s,y*(1-c)+z*s+slide,z*(1-c)-y*s];
 };
 if(/^GA(CycleCam|CamGear|CamFast)/.test(k))return turn(-t/2,0,-98);
 if(k==='GATimingPinion')return turn(t+pi,0,0);
 const tag=k.slice(-3);
 if(!/^[IE][AB][LR]$/.test(tag))return gaPose(o,t+pi);
 const [rise,rock,rod,lift]=cycleRow(tag,angle),side=tag[2]==='R'?1:-1;
 if(/^GA(Link(Arm|Nut|Screw)|RailArm)/.test(k))return turn(side*rock,side*318,-64);
 if(k.startsWith('GASlopePush'))return turn(side*rod,side*50,-98,side*rise);
 if(k.startsWith('GASlope')){
  if(/^GASlope(Valve|Retainer|Lock[12])/.test(k))return [1,0,-side*lift*Math.cos(slopeAngle),lift*Math.sin(slopeAngle)];
  if(k.startsWith('GASlopeSpring'))o.compression=-lift;
  return [1,0,0,0];
 }
 if(k.startsWith('GATappet'))return [1,0,side*rise,0];
 if(k.startsWith('GAPathPush'))return turn(side*rod,side*50,-98,side*rise);
 if(/^GA(PathLever|FormLever|Adjust|Locknut)/.test(k))return turn(side*rock,side*318,-29);
 if(/^GA(Valve|Retainer|Lock[12])/.test(k))return [1,0,-side*lift,0];
 if(k.startsWith('GASpring'))o.compression=lift;
 return [1,0,0,0];
}
function hitsCover(o){
 if(rockerMotion()&&o.key.startsWith('GALinkArm')&&+$('range').value===0){
  const tag=o.key.slice(-3),a=cycleRow(tag,+$('crankAngle').value)[1],poses=linkContact[tag.slice(0,2)];
  const closest=poses.reduce((p,q)=>Math.abs(q[0]-a)<Math.abs(p[0]-a)?q:p);
  return Object.keys(closest[1]).length>0;
 }
 if(G.value!=='covertravel'||!o.key.startsWith('GAPathLever')||+$('range').value>0)return false;
 const tag=o.key.slice(-3),center=tag[0]==='I'?465:250.5;
 return Math.abs(+$('crankAngle').value-center)<center-cycleCover[tag].first_contact_deg[1];
}
function updateCycle(){
 const angle=+$('crankAngle').value;
 $('degrees').textContent=angle+'°';
 if(!cycleViews.includes(G.value))return;
 const t=angle*pi/180;
 const deck=210.5-35.2-35.5*Math.cos(t)-Math.sqrt(131**2-(35.5*Math.sin(t))**2);
 $('liftReadout').textContent=['I','E'].map(k=>{
   const lift=cycleRow(k+'AL',angle)[3];
   if(G.value==='slopecycle'||rockerMotion())return (k==='I'?'Intake':'Exhaust')+' '+lift.toFixed(2)+' mm lift';
   return (k==='I'?'Intake':'Exhaust')+' '+lift.toFixed(2)+' mm lift · '+(deck-lift).toFixed(2)+' mm to piston';
 }).join('  /  ');
}
for(const b of document.querySelectorAll('#valvePanel button'))b.onclick=()=>{
 $('crankAngle').value=b.dataset.angle;updateCycle();draw();
};
function gaPose(o,t){
 if(!t)return [1,0,0,0];
 const c=Math.cos(t),s=Math.sin(t);
 if(/^GA(OffsetCrank|Crank|Fly|LockPlate|Pilot)/.test(o.key))return [c,s,0,0];
 if(o.group!=='GA piston group')return [1,0,0,0];
 const bank=o.key.at(-2)==='R'?1:-1,phase=o.key.endsWith('F')?1:-1;
 const radius=35.5,rod=131,cy=bank*phase*radius;
 const sinRod=-phase*radius*s/rod,cosRod=Math.sqrt(1-sinRod*sinRod);
 if(/^GA(Rod|Bush|Shell)/.test(o.key))return [cosRod,sinRod,cy*(c-cosRod),cy*(s-sinRod)];
 return [1,0,cy*(c-1)+bank*rod*(cosRod-1),0];
}
const scope=$('explodeScope');
let explodeSets=new Map(),scopeView='';
function updateScopes(){
 const motion=pulling()||shiftStudy()||wiping()||opening()||wheelTest()||trialView();
 const off=motion||solo||active.length<2;
 scope.hidden=$('assemble').hidden=off;
 if(off){if(motion)scope.value='';return;}
 const previous=scopeView===G.value?scope.value:'';
 scopeView=G.value;
 scope.replaceChildren(new Option(['service','fittedcar','brakecar','rearcar','boxcar','portcar','baseline'].includes(G.value)&&!category.value&&!hidden.size?'Entire vehicle':'All visible parts',''));
 explodeSets.clear();
 function section(title,entries){
  const list=document.createElement('optgroup');
  list.label=title;
  for(const [label,items] of entries){
   if(items.length<2||items.length===active.length)continue;
   const key=title+'/'+label;
   list.append(new Option(label+' ('+items.length+')',key));
   explodeSets.set(key,new Set(items));
  }
  if(list.children.length)scope.append(list);
 }
 section('Assemblies',[
  ['GA induction and fuel',djetInstalled],['GA exhaust',o=>o.key.startsWith('FlowPlate')||hotSide(o)||newExhaust(o)],['Rear pump and filter',o=>fitting(o)||o.group===rearGroups[1]||o.group===exhaustGroups[4]||o.group===connectionGroups[0]],['Heating system',o=>flowPart(o)||[rearGroups[2],rearGroups[3],connectionGroups[1]].includes(o.group)],['Gearbox',gearbox],['Engine',gaPart],['Engine supports',engineSupport],['Transmission mounts',o=>gearSupport(o)||o.key==='HungCover'],
  ['Front suspension and steering',axlePart],['Cabin trim',o=>cabinPart(o)||o.key==='DashStrip'],['Cabin controls',controlsPart],
  ['Wiper system',o=>wipePart(o)||bladePart(o)],['Front air system',o=>intakePart(o)||ductPart(o)],
  ['Right rear module',o=>rearModule(o)&&o.key.endsWith('R')],['Left rear module',o=>rearModule(o)&&o.key.endsWith('L')],
  ['Pressure regulator',regulatorBody],['Master outlet',banjoSet],['Tunnel brake line',o=>o.group==='Brake tunnel line'],
  ['Brake warning switch',warningContact],['Brake pushrod',pushRod],['Reservoir filler',filler],['Reservoir bracket',strapSet],
  ['Parking brake levers',leverPart],['Caliper adjusters',adjustPart],['Rear bleeders',bleedPart],['Rear shields',shield],
  ['Right rear caliper',o=>caliper(o)&&o.key.endsWith('R')],['Left rear caliper',o=>caliper(o)&&o.key.endsWith('L')],
  ['Right rear brake',o=>rearBrake(o)&&o.key.endsWith('R')],['Left rear brake',o=>rearBrake(o)&&o.key.endsWith('L')],
  ['Outer console mounts',outerStack],['Rear suspension arms',trailingPart],['Fuel tank assembly',fuelPart]
 ].map(([label,test])=>[label,active.filter(test)]));
 const groups=new Map();
 for(const o of active){
  if(!o.group)continue;
  if(!groups.has(o.group))groups.set(o.group,[]);
  groups.get(o.group).push(o);
 }
 section('Part groups',[...groups].sort(([a],[b])=>a.localeCompare(b)));
 if(explodeSets.has(previous))scope.value=previous;
 else if(previous)$('range').value=0;
 scope.disabled=!explodeSets.size;
}
function exploded(o,shift){
 const fraction=active.length>1?+$('range').value/100:0;
 const members=explodeSets.get(scope.value);
 if(!fraction||members&&!members.has(o))return [0,0,0];
 if(!members)return shift.map(x=>x*fraction);
 // Keep authored removal directions. Space repeated fasteners and parts
 // with a common offset out around the centre of this assembly.
 if(!members.origin){
  const items=[...members];
  members.origin=[0,1,2].map(i=>items.reduce((v,p)=>v+p.lo[i]+p.span[i]/2,0)/items.length);
 }
 return shift.map((x,i)=>fraction*(x+.42*(o.lo[i]+o.span[i]/2-members.origin[i])));
}
scope.onchange=()=>draw();
$('assemble').onclick=()=>{scope.value='';$('range').value=0;draw()};
function draw(at=null){
 if(!ready||!active.length)return;
 const range=$('range');
 $('amount').hidden=range.max!=='300';$('amount').textContent=range.value+'%';
 return renderScene({gl,canvas,program,prints,active,az,el,zoom,pan,G,solo,pick,range},at)
}
function renderScene({gl,canvas,program,prints,active,az,el,zoom,pan,G,solo,pick,range,secondary=false},at){
 const U=k=>gl.getUniformLocation(program,k);
 let d=Math.min(2,window.devicePixelRatio||1),w=Math.floor(canvas.clientWidth*d),h=Math.floor(canvas.clientHeight*d);
 if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h}
 const motion=!secondary&&shiftStudy()?shiftMotion.samples[(+$('shaftOffset').value/4+1)*5 + +range.value]:null;
 if(motion&&!at){
  const pair=(G.value==='shifttravel'?'TrialSocket':'LinkCup')+' ShiftBall';
  const overlap=motion.overlap_mm3[pair];
  $('trialReadout').textContent=motion.dx+' mm · '+(overlap?'Interference '+overlap.toFixed(2)+' mm³':'Socket gap '+motion.gap_mm[pair].toFixed(2)+' mm')+' · Bar gap '+motion.gap_mm['LinkRod SupportBar'].toFixed(2)+' mm';
 }
 const slopeMode=G.value==='slopepull';
 const gridMode=G.value==='gridpull';
 const pulls=heatHand()?heatRelease():hxMoves()?hxMoves():flexView()?flexFrames(G.value==='pivotheat'):accessTrials[accessKey()]|| (clipAccess()?clipPath:G.value==='clipbail'?clipBail:G.value==='railpull'?railPull:G.value==='linkpull'?linkPull:null);
 const tilt=pulls&&!secondary&&!solo?pulls[+range.value]:null;
 const pull=tilt?tilt.mm:!secondary&&pulling()&&!solo?(gridMode?gridStops:pullStations)[+range.value]:null;
 const witness=slopeMode&&pull!==null?['','Tube','SealOuter'][+range.value]:'';
 const touched=tilt?new Set(tilt.hits):gridMode&&pull!==null?pullContacts(pull):null;
 if(tilt&&!at&&flexView()){
  $('trialReadout').textContent=tilt.deg+'° · '+tilt.lift_mm+' mm lift · '+(tilt.hits.length?'Heater contact':tilt.deg?'No overlap at pose':'Seated');
 }else if(tilt&&!at&&hxMoves()){
  $('trialReadout').textContent=Number(tilt.mm.toFixed(2))+' mm · '+(tilt.ring?'Inner seal contact':tilt.hits.length?'Contact':'No hit at sample');
 }else if(tilt&&!at&&accessTrials[accessKey()]){
  $('trialReadout').textContent=Number(tilt.mm.toFixed(2))+' mm · '+Number(tilt.deg.toFixed(2))+'° · '+(tilt.hits.length?'Contact':'No hit at sample');
 }else if(tilt&&!at&&clipAccess()){
  $('trialReadout').textContent=Number(tilt.mm.toFixed(2))+' mm · '+Number(tilt.deg.toFixed(2))+'° · X '+Number(tilt.dx.toFixed(2))+' mm';
 }else if(tilt&&!at&&G.value==='clipbail'){
  $('trialReadout').textContent=tilt.deg+'° · '+(tilt.hits.length?'Rigid contact':'Seated');
 }else if(tilt&&!at){
  $('trialReadout').textContent=tilt.mm+' mm · '+tilt.deg+'° · '+(tilt.hits.length?'Contact':'Clear at sample');
 }else if(pull!==null&&!at&&slopeMode){
  $('trialReadout').textContent=['Installed','Metal lip at ledge · contact','Seal at ledge · contact'][+range.value];
 }else if(pull!==null&&!at){
  const what=['Tube','SealOuter','SealInner'].filter(k=>touched&&[...touched].some(p=>p.startsWith('GAPath'+k)));
  const labels={Tube:'Metal tube',SealOuter:'Outer seal',SealInner:'Inner seal'};
  const result=what.length?what.map(k=>labels[k]).join(' + ')+' contact':'No fastener overlap';
  $('trialReadout').textContent=pull+' mm · '+(gridMode?result:pull?'Two exhaust tube contacts':'Installed position');
 }
 const wipe=(!secondary&&wiping())?wiperMotion.poses[+range.value]:null;
 if(wipe&&!at)$('trialReadout').textContent=wipe.angle+'° crank · '+wipe.sweep.toFixed(1)+'° spindle';
 const sample=(!secondary&&opening())?lidStudy().poses[+range.value]:null;
 if(sample&&!at&&lifting()){
  $('trialReadout').textContent=Number(sample.angle.toFixed(1))+'° · '+(sample.mesh_contacts.length?'Check contact':'No mesh contact');
 }else if(sample&&!at){
  const contact=Object.entries(sample.tested_mm3).filter(([,mm3])=>mm3>.001);
  $('trialReadout').textContent=sample.angle+'° · '+(contact.length?contact.some(([k])=>k.startsWith('FitE05'))?'Hinges + lid touch cowl':'Hinges touch cowl':'No overlap found');
 }
 if((!secondary&&wheelTest())&&!at){
  const angle=+range.value,gap=(corrected(G)?fitRailGaps:rearRailGaps)[angle];
  $('trialReadout').textContent=(angle?'−':'')+angle+'′'+(gap===undefined?' · sample at 0, 10, 30, 50′':' · Rail '+(gap>0?'+':'')+gap.toFixed(2)+' mm');
 }
 if((!secondary&&trialView())&&!at){
  const mm=+range.value,gap=(mm+carrierTravel.gap).toFixed(1);
  $('trialReadout').textContent=mm+' mm · '+(G.value==='mountcompare'?'Plate offset '+mm+' mm':G.value==='wallfit'?'Rim gap '+gap+' mm':rearMountViews.includes(G.value)?'Contact '+forkContact[mm].toFixed(1)+' mm²':'CV offset '+mm+' mm');
 }
 if(at){beginPicking(w,h);if(hitValid)return readHit(at,w,h)}
 else if(!secondary){hitValid=false;clearHover()}
 gl.viewport(0,0,w,h);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 const a=Math.cos(az),b=Math.sin(az),c=Math.cos(el),s=Math.sin(el),rot=[a,-b*s,b*c,b,a*s,-a*c,0,c,s];
 let lo=[Infinity,Infinity,Infinity],hi=lo.map(x=>-x);
 for(const o of active){
 const mountedFuel=bankViews.includes(G.value)||['service','loopfit','breathing','fuelpath'].includes(G.value);
 const portPose=jet(o)&&(mountedFuel||['intakefit','retainer'].includes(G.value))?jetPose[o.key.slice(-2)]:mountedFuel&&regulator(o)?fuelPose.regulator:null;
 const sweep=portPose?portPose:motion?motion.pose[shiftMotion.groups[o.key==='TrialSocket'?'LinkCup':o.key]]:wipe&&(wipe[wiperMotion.moving[o.key]]||bladeMotion.poses[+range.value][bladeMotion.moving[o.key]]);
 o.spin=sweep?sweep.slice(0,9):neutralSpin;
 const shift=sample||wipe||motion?[0,0,0]:o.offset.slice();
 const group=sample&&lifting()?lampMotion.moving[o.key]:null;
 const turning=sample&&(lifting()?!!group:lidStudy().moving.includes(o.key));
 const angle=turning?(group?sample[group][0]:sample.angle)*pi/180:0;
 const lc=Math.cos(angle),ls=Math.sin(angle),[px,,pz]=lidStudy().axis;
 // The shader adds body offsets after rotation. Include the original X
 // registration in the moving transform and remove it from the final offset.
 const dx=bodyPose[o.key]||0;
 o.lid=group?[lc,ls,sample[group][1]+dx*lc,sample[group][2]-dx*ls]:[lc,ls,px*(1-lc)-pz*ls,pz*(1-lc)+px*ls];
 o.compression=0;
 o.joint=cycleViews.includes(G.value)?cyclePose(o,+$('crankAngle').value):gaPose(o,secondary||$('angleControl').hidden?0:+$('crankAngle').value*pi/180);
 if(['boxcar','portcar'].includes(G.value)){
  // Match the parked FreeCAD assembly, including the tang and counter-rotating idler.
  if(cycleSet.has(o.key)||o.key.startsWith('GAFormLever'))o.joint=cyclePose(o,180);
  if(o.key==='GAPumpDrive')o.joint=[0,-1,98,-98];
  if(o.key==='GAPumpIdler')o.joint=[0,1,-123,-123];
 }
 if(['sillend','sillbase','sillpin'].includes(G.value)){
  shift[1]=0;shift[2]=(shift[2]+({sillend:0,sillbase:52,sillpin:-42})[G.value])*.52;
 }
 // Keep the head fixed in the inspection views. Withdraw inserts toward
 // the chamber, then slide the guide, spring and locks out of the gallery.
 if(G.value==='valves'||G.value==='chambers'){
  const travel={Head:0,Valve:-125,Insert:-48,Guide:91,Spring:141,Retainer:183,Lock:210};
  const part=o.key.match(/^GA(Head|Valve|Insert|Guide|Spring|Retainer|Lock)/)[1];
  shift[0]=part==='Lock'?(o.key.startsWith('GALock1')?8:-8):0;
  shift[1]=travel[part];shift[2]=0;
 }else if(valvePart(o)&&['engine','powertrain','gabank','service'].includes(G.value)){
  shift[0]=0;shift[1]=(o.key.endsWith('R')?1:-1)*395;shift[2]=0;
 }
 if(G.value==='porthead'){
  // Leave the casting fixed and pull each guide along its bore axis.
  shift.splice(0,3,0,o.key.startsWith('GAPortGuide')?-142:0,0);
 }
 if(G.value==='airfit'&&gaPart(o))shift.fill(0);
 if(G.value==='airspace')shift.splice(0,3,airPart(o)?0:-430,0,0);
 if(G.value==='oilfit'&&o.group==='GA crankcase')shift.fill(0);
 if(G.value==='oilpump'||G.value==='pumppair'){
  shift[0]=(shift[0]+158)*.75;
  if(o.key==='GAPumpIdler')shift[2]=-22;
 }
 if(G.value==='oilfilter')shift[1]-=100;
 if(G.value==='sender'||G.value==='strainer')shift[2]+=60;
 if(G.value==='pressure'&&o.key.startsWith('GAOilRelief'))shift[1]+=64;
 if((railViews.includes(G.value)||clipViews.includes(G.value))&&o.key.startsWith('GARailHead'))shift.fill(0);
 if(clipViews.includes(G.value)&&o.key.startsWith('GAClipBail'))shift[1]*=G.value==='clipfit'?2.4:1;
 if(G.value==='heatcut'&&o.key==='GAPortCutHeadR')shift.fill(0);
 if(G.value==='heatcut'&&o.key!=='GAPortCutHeadR')shift[2]-=44;
 if(['thermalfit','pivotfit'].includes(G.value)&&o.key.startsWith('GAPivotBail'))shift[1]*=2.4;
 if(['railfit','clipfit','pivotfit'].includes(G.value)&&/^GARail(Cork|Cover)/.test(o.key))shift[1]*=3;
 if(G.value==='boxseat'&&o.key.startsWith('GAFormHead'))shift.fill(0);
 if(G.value==='rockerfit'){
  shift[0]=shift[2]=0;
  shift[1]=armPart(o)?-118:0;
 }
 if(G.value==='follower'){
  const [y,z]=o.key.startsWith('GAPush')?[5,38]:o.key.startsWith('GATappet')?[-40,-7]:
   o.key.startsWith('GASealInner')?[-16,-2.6]:o.key.startsWith('GASealOuter')?[23,3.7]:[0,0];
  shift[0]=0;shift[1]=y;shift[2]=z;
 }
 if(G.value==='jackpoint')shift[1]+=185;
 if(G.value==='hatch'||G.value==='hatchunder'||G.value==='rain')shift[2]-=645;
 if(G.value==='rearbumper'||G.value==='bumperback')shift[0]-=745;
 if((!secondary&&wheelTest())){
  o.shift=[0,0,0];
  if(['RubberRR','SportRR'].includes(o.key)){
   // Rotate about the wheel center, compensating the shader's Z 216 datum.
   const t=+range.value*pi/10800,c=Math.cos(t),s=Math.sin(t),y=691.5,z=150-216;
   o.joint=[c,s,y*(1-c)+z*s,z*(1-c)-y*s];
  }
 }else if((!secondary&&trialView())){
  const mm=active.length>1?+range.value:0;
  const moving=G.value==='mountcompare'?o.group==='Registered carrier':movingUnit(o)||o.key==='ForkCover';
  o.shift=[moving?mm:0,0,0];
 }else o.shift=secondary?shift.map(x=>x*range.value/100):exploded(o,shift);
 if(tilt){
  o.shift=[0,0,0];
  if(flexView()&&o.key==='GAPivotBail'+(heatHand()||'L')){
   const hand=heatHand()==='R'?1:-1;
   const a=-hand*tilt.deg*pi/180,c=Math.cos(a),s=Math.sin(a);
   o.joint=[c,s,hand*282*(1-c)-55*s,-55*(1-c)-hand*282*s];
  }else if(hxMoves()){
   if(o.key.endsWith(hxTag())){o.shift=tilt.shift.slice();o.joint=tilt.joint;}
  }else if(accessTrials[accessKey()]){
   if(o.key.endsWith(accessKey())){o.shift=tilt.shift.slice();o.joint=tilt.joint;}
  }else if(G.value==='clipbail'&&o.key==='GAClipBailL'){
   const a=tilt.deg*pi/180,c=Math.cos(a),s=Math.sin(a);
   o.joint=[c,s,-282*(1-c)-9*s,-9*(1-c)+282*s];
  }else if(/^GASlope(Tube|SealInner|SealOuter)IAR$/.test(o.key)){o.shift=tilt.shift.slice();o.joint=tilt.joint;}
 }else if(pull!==null){
  const row=(slopeMode?slopeData.pull:tubePull)[o.key.slice(-3)];
  const mm=slopeMode&&row&&witness?row[witness].pull_mm:pull;
  o.shift=row?row.axis.map(v=>v*mm):[0,0,0];
 }
 if(motion)o.shift=[0,0,0];
 if(portPose)o.shift=o.shift.map((v,i)=>v+portPose[9+i]);
 else if(sweep)o.shift=sweep.slice(9);
 if(bankViews.includes(G.value)||accessIds.includes(G.value)||['accessfit','pivotheat'].includes(G.value))o.shift[0]+=bankOffsets[o.key]||0;
 if(slopeViews.includes(G.value)){
  if(trialShaft(o))o.shift[2]+=slopeData.shaft_shift_mm;
  if(/^GAForm(Cork|Cover)/.test(o.key))o.shift[2]+=slopeData.rail_shift_mm;
 }
 if(gridViews.includes(G.value)&&trialShaft(o))o.shift[2]+=9;
 if(G.value==='gridlimit'&&!trialShaft(o)){
  o.shift[0]+=serviceOffsets[o.key]||0;
  o.joint=cyclePose(o,360);
 }
 if(bankServiceViews.includes(G.value))o.shift[0]+=serviceOffsets[o.key]||0;
 if(G.value==='branchfit'&&heatGuide(o))o.shift=o.shift.map((v,i)=>v+guidePose[o.key.slice(-1)][i]);
 if(!group&&corrected(G)&&bodyPose[o.key])o.shift[0]+=bodyPose[o.key];
 if((tubViews.includes(G.value)||['service','fittedcar','brakecar','rearcar','boxcar','portcar','supportdrive','servicedrive','exhaustdrive','connections','hangerdrive'].includes(G.value))&&cabinPose[o.key])o.shift[0]+=cabinPose[o.key][0];
 const [co,si,dy,dz]=o.joint;
 for(let i=0;i<3;i++){
 const u=rot[i],v=rot[i+3],w=rot[i+6],y=v*co+w*si,z=w*co-v*si;
 let center=u*(o.lo[0]+o.span[0]/2+o.shift[0])+y*(o.lo[1]+o.span[1]/2)+z*(o.lo[2]+o.span[2]/2-216)+v*(dy+o.shift[1])+w*(dz+216+o.shift[2]);
 let rad=(Math.abs(u)*o.span[0]+Math.abs(y)*o.span[1]+Math.abs(z)*o.span[2])/2;
 if(sweep){
  // Project the transformed box axes, including the inclination of the cowl.
  center=u*o.shift[0]+v*o.shift[1]+w*o.shift[2];rad=0;
  for(let j=0;j<3;j++){
   const f=u*o.spin[3*j]+v*o.spin[3*j+1]+w*o.spin[3*j+2];
   center+=f*(o.lo[j]+o.span[j]/2);rad+=Math.abs(f)*o.span[j]/2;
  }
 }else if(turning){
  const x=u*lc-w*ls,t=u*ls+w*lc;
  center=x*(o.lo[0]+o.span[0]/2)+v*(o.lo[1]+o.span[1]/2)+t*(o.lo[2]+o.span[2]/2)+u*o.lid[2]+w*o.lid[3];
  rad=(Math.abs(x)*o.span[0]+Math.abs(v)*o.span[1]+Math.abs(t)*o.span[2])/2;
 }
 if(o.bearingFaces)rad+=Math.abs(w)*range.value*.28;
 lo[i]=Math.min(lo[i],center-rad);hi[i]=Math.max(hi[i],center+rad)}}
 let mid=lo.map((_,i)=>lo.reduce((sum,x,j)=>sum+(x+hi[j])*.5*rot[i*3+j],0));
 const fixed=!secondary&&!solo&&+range.value===0,detail=G.value==='corner'&&fixed,cowlFit=G.value==='cowlfit'&&fixed,post=G.value==='post'&&fixed;
 if(G.value==='footwell'&&fixed)mid=[-77,-502,170];
 if(post)mid=[594,-610,1018];
 if(detail)mid=[-1128,-733,445];
 if(cowlFit)mid=[-5,0,680];
 const underCowl=!secondary&&G.value==='wiperfit'&&!solo&&active.some(wipePart);
 if(underCowl)mid=[-108,0,601];
 const unions=G.value==='fuelfit'&&fixed&&active.some(o=>o.group==='Fuel tank fittings');
 if(unions)mid=[-231,74,143];
 const gaugeView=fixed&&['dashglass','dashback'].includes(G.value);
 if(gaugeView)mid=[142,-341,689];
 const size=gaugeView?zoom*Math.min(w/358,h/202):unions?zoom*Math.min(w/115,h/80):underCowl?zoom*Math.min(w/306,h/191):G.value==='footwell'&&fixed?zoom*Math.min(w/402,h/285):post?zoom*Math.min(w/245,h/173):detail?zoom*Math.min(w/655,h/445):cowlFit?zoom*Math.min(w/925,h/510):1.86*zoom*Math.min(w/(hi[0]-lo[0]),h/(hi[1]-lo[1]));
 gl.uniformMatrix3fv(U('rot'),false,rot);gl.uniform3f(U('sc'),size/w,size/h,gaugeView||unions||underCowl||detail||cowlFit||post||G.value==='footwell'?-.00042:-1.95/(hi[2]-lo[2]+.01));gl.uniform2fv(U('pan'),pan);
 gl.uniform1i(U('panelLight'),['hood','hoodframe','hoodhinge','hoodlatch','hoodbed'].includes(G.value));
 gl.uniform1i(U('picking'),!!at);gl.uniform1i(U('installed'),G.value==='glassfit');
 const panes=[];
 function paint(o,transparent){
 gl.uniform1i(U('screenStudy'),o.key==='G01'&&(G.value==='windshield'||G.value==='glassfit'));
 gl.uniform1i(U('lens'),dialLens(o));
 gl.uniform1i(U('weave'),o.key.startsWith('DoorSkin')?2:['DashFacing','GloveFace','RadioBlank'].includes(o.key)?1:0);
 const tx=prints.get(o.key);gl.uniform1i(U('printed'),!!tx);
 if(tx){gl.bindTexture(gl.TEXTURE_2D,tx);gl.uniform4f(U('paper'),o.lo[1],o.lo[2],o.span[1],o.span[2])}
 gl.uniform1i(U('glazing'),transparent);gl.uniform1i(U('amber'),o.key.startsWith('L15'));
 gl.uniformMatrix3fv(U('spindle'),false,o.spin);
 const lip=wipe&&bladeMotion.plane[o.key];
 if(lip){gl.uniform4fv(U('lipPlane'),lip);gl.uniform3fv(U('delta'),o.shift)}
 else gl.uniform4f(U('lipPlane'),0,0,0,0);
 if(o.compression<0)gl.uniform3f(U('springAxis'),Math.cos(slopeAngle),-Math.sin(slopeAngle),slopeData.face_z_mm);
 gl.uniform1f(U('compression'),o.compression||0);
 gl.uniform4fv(U('joint'),o.joint);gl.uniform4fv(U('lid'),o.lid);
 const mesh=tilt&&flexView()&&o.key==='GAPivotBail'+(heatHand()||'L')&&tilt.lift_mm?flexShapes()[tilt.lift_mm]:o;
 gl.bindVertexArray(mesh.vao);gl.uniform3fv(U('off'),o.shift.map((x,i)=>x-mid[i]));
 gl.uniform1i(U('topFinish'),o.key==='E10');
 gl.uniform1i(U('chrome'),(o!==pick||solo)&&(o.key==='B01'||o.key==='B05'||o.key.startsWith('B04')||/^G0[3456]|^Release(Lever|Lock|Pivot)|^GearLever$/.test(o.key)));
 let id=o.i+1;
 gl.uniform3fv(U('color'),at?[(id&255)/255,(id>>8)/255,0]:o===pick&&!solo?[1,.58,.1]:(hitsCover(o)||(witness&&o.key.startsWith('GASlope'+witness))||(touched?touched.has(o.key):pull>0&&o.key.startsWith('GAPathTubeE'))||(G.value==='gridlimit'&&!secondary&&!+range.value&&o.key==='GABenchShaftBR')||(G.value==='shaftclash'&&!secondary&&!+range.value&&o.key.startsWith('GABenchStud')))?[.94,.12,.04]:(!secondary&&wheelTest())&&/^R(08|12|13|14)R$/.test(o.key)?[.86,.32,.2]:o.rgb);
 if(mesh.bearingFaces){
   // One selectable service number. Matching offsets in the visible and ID passes.
   const deep=mesh.tray==='GeneratorBearings',radial=mesh.tray==='RadialSeals';
   const seal=[.18,.21,.24],cage=[.73,.53,.30],bright=[.84,.89,.93];
   const hub=mesh.tray==='RearBearing';
   const mains=mesh.tray==='MainSets',pack=mesh.tray==='RingPack',oil=mesh.tray==='OilControl',rail=oil&&mesh.bearingFaces.length===3;
   const railSteel=[.62,.69,.74];
   const shades=hub?[o.rgb,railSteel,railSteel,seal,seal,railSteel,railSteel,cage,cage,bright,bright]:mains?[o.rgb,railSteel,[.52,.59,.64],o.rgb,o.rgb]:pack?[[.43,.5,.56],[.46,.51,.55],railSteel,cage,railSteel]:
                rail?[railSteel,cage,railSteel]:oil?[o.rgb,cage]:radial?[o.rgb,[.66,.71,.76],bright]:deep?[o.rgb,[.55,.61,.67],seal,seal,cage,cage,[.50,.55,.60],bright]:
                   [o.rgb,[.55,.61,.67],cage,bright];
   const dz=(hub?[0,.58,-.58,1,-1,.80,-.80,.36,-.36,.17,-.17]:mains?[0,1,-1,0,0]:pack?[1,.5,-1,-.5,0]:rail?[-1,0,1]:oil?[.5,-.5]:radial?[0,-1,1]:deep?[.63,-.63,1,-1,.30,-.30,0,0]:[1,-1,0,0]);
   let offset=0;
   mesh.bearingFaces.forEach((count,i)=>{
     const zone=pack?i%5:i,split=dz[zone]*range.value*.28;
     gl.uniform3fv(U('off'),o.shift.map((x,j)=>x-mid[j]+(j===(mains?1:2)?split:0)));
     if(!at&&(o!==pick||solo))gl.uniform3fv(U('color'),shades[zone]);
     gl.drawElements(gl.TRIANGLES,count*3,mesh.wide?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,offset);
     offset+=count*(mesh.wide?12:6);
   });
   return;
 }
 if(mesh.lampFaces&&!at&&(o!==pick||solo)){
   const shades=[o.rgb,[.15,.17,.19],[.54,.39,.24],[.58,.77,.84]];
   let offset=0;
   mesh.lampFaces.forEach((count,i)=>{
     if(count&&(i===3)===transparent){
       gl.uniform3fv(U('color'),shades[i]);
       gl.drawElements(gl.TRIANGLES,count*3,mesh.wide?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,offset);
     }
     offset+=count*(mesh.wide?12:6);
   });
   return;
 }
 gl.drawElements(gl.TRIANGLES,mesh.faces*3,mesh.wide?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,0)}
 for(const o of active){
   if(!at&&o.lampFaces&&(o!==pick||solo)){paint(o,false);panes.push(o)}
   else if(!at&&(glass(o)||(G.value==='calrim'&&o.key==='SportRR')||(['brakefit','brakeleft'].includes(G.value)&&raisedWheel(o)))&&o!==pick&&!solo)panes.push(o);else paint(o,false)
 }
 if(at){hitValid=true;return readHit(at,w,h)}
 if(panes.length){
   const depth=o=>o.lo.reduce((sum,x,i)=>sum+rot[2+i*3]*(x+o.span[i]*.5+o.shift[i]),0);
   panes.sort((a,b)=>depth(a)-depth(b));
   gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
   gl.depthMask(false);
   for(const o of panes)paint(o,true);
   gl.depthMask(true);gl.disable(gl.BLEND)
 }
}

function pose(a=-.63,e=.39){az=a;el=e;zoom=1;pan=[0,0];draw()}
function viewFor(o){
 if(o.tray)return 'pet'+o.tray.toLowerCase();
 if(o.key==='DashStrip')return 'dashstrip';
 if(thermalPart(o))return 'thermalfit';
 if(o.group==='GA exhaust sections')return 'heatcut';
 if(o.group==='GA pivot study')return 'pivotfit';
 if(clipPart(o))return 'clipfit';
 if(o.group==='GA tube sections')return 'clipsection';
 if(railPart(o))return 'railfit';
 if(linked(o))return 'linkfit';
 if(slopeGroups.includes(o.group))return 'slopefit';
 if(gridGroups.includes(o.group))return 'gridfit';
 if(trialShaft(o))return 'shaftbench';
 if(portParts(o))return o.key.endsWith('L')?'porthead':'portfit';
 if(cableTrial(o))return 'boxcar';
 if(formed(o))return o.key.startsWith('GAFormLever')?'boxarms':o.key.startsWith('GAFormHead')?'boxfit':'boxpress';
 if(o.key==='GACycleCam')return 'valvecycle';
 if(bankServiceGroups.includes(o.group))return 'bankservice';
 if(bankGroups.includes(o.group))return 'bankfit';
 if(breatherGroups.includes(o.group))return 'breatherfit';
 if(seatingGroups.includes(o.group))return 'plugreview';
 if(fillerParts(o))return 'oilfiller';
 if(emissionGroups.includes(o.group))return o.key.startsWith('VaporLine')?'vaporlines':o.group===emissionGroups[0]?'canister':'flashback';
 if(sparkPart(o))return sparkGroupsView[sparkGroups.indexOf(o.group)];
 if(airBox(o))return 'airbox';
 if(airControl(o))return ['coldstart','idleair','linkage'][controlGroups.indexOf(o.group)];
 if(fuelStudy(o))return 'fuelpath';
 if(flowPart(o))return 'flowfit';
 if(runnerPart(o))return 'intakefit';
 if(throttlePart(o))return 'throttle';
 if(jet(o))return 'injectors';
 if(regulator(o))return 'fuelreg';
 if(heatGuide(o))return o.key.endsWith('L')?'guideleft':'guideright';
 if(o.group===railGroup)return 'fuelrails';
 if(hungPart(o))return o.key==='HungCover'?'coverposts':'newexhaust';
 if(fitting(o))return o.group==='Fuel hose clips'?'rearplumbing':'pumpmount';
 if(connectionGroups.includes(o.group))return ['fuelplumbing','blower','shifttravel','hanger'][connectionGroups.indexOf(o.group)];
 if(exhaustParts(o))return ['leftheat','rightheat','muffler','gaexhaust','fuelrear'][exhaustGroups.indexOf(o.group)];
 if(rearService(o))return ['shiftrod','rearflow','flappers','heating','servicelayout'][rearGroups.indexOf(o.group)];
 if(retired.has(o.key)&&tubFit(o))return 'supportdrive';
 if(supportNew(o))return engineSupport(o)?'enginebar':'gearfix';
 if(liftPart(o))return o.key.endsWith('L')||o.key==='LiftNose'?'liftpair':o.key.startsWith('LiftOuter')?'pivotouter':o.key.startsWith('LiftInner')?'pivotinner':'lamptravel';
 if(circuitPart(o))return bladePart(o)?'bladeparts':ductPart(o)?'distribution':o.group==='Washer system'?'washroute':'fuelrun';
 if(cowlPart(o))return intakePart(o)?'airintake':wipePart(o)?'wipers':o.group==='Washer bottle'?'washer':'pipes';
 if(fuelPart(o))return o.group==='Filler and vent'?'filler':o.group==='Tank sender'?'fuelsender':o.group==='Tank retention'?'fuelmount':'fueltank';
 if(stowPart(o))return o.group==='Front tow attachment'?'towfit':'sparefit';
 if(bayPiece(o))return o.group==='Lamp well cable route'?'baycable':o.group==='Spare wheel floor'?'baypan':o.key.endsWith('L')?'frontbay':o.key==='BayBraceR'?'baybrace':'lampwell';
 if(nosePiece(o))return 'crosspanel';
 if(o.group==='Hinge profile trial')return 'hoodtrace';
 if(releasePiece(o))return o.group==='Lower hood lock'?'lowerlock':o.group==='Front release cable'?'pullroute':'hoodsprings';
 if(hoodPiece(o))return 'hood';
 if(drainPiece(o))return 'drains';
 if(gutterPart(o))return 'gutter';
 if(bogePart(o))return 'boge';
 if(swayPart(o))return 'sway';
 if(crownFit(o))return 'rearmodule';
 if(koni(o))return o.group==='Koni front inserts'?'konifront':'konirear';
 if(pressureStudy(o))return ({'Brake pressure regulator':'proportioning','Front distribution':'frontlines','Rear distribution':'rearlines','Brake tunnel line':'tunnelpipe','Front L brake hose':'fronthose','Front R brake hose':'frontbrakehoser','Rear L brake hose':'rearhose','Rear R brake hose':'rearbrakehoser'})[o.group];
 if(brakeMaster(o))return 'brakemaster';
 if(brakeTank(o))return 'brakejar';
 if(feedTube(o))return 'brakefeed';
 if(releasePart(o))return 'handrelease';
 if(parkingCable(o))return 'parkcables';
 if(raisedWheel(o)||shield(o)||brakeControl(o))return o.key.endsWith('R')?'brakefit':'brakeleft';
 if(caliper(o))return o.key.endsWith('R')?'rearcaliper':'calleft';
 if(rearBrake(o))return o.key.endsWith('R')?'rearbrakes':'padleft';
 if(o.key==='RBEqual')return 'padcompare';
 if(outerPart(o))return o.key==='OCInnerR'?'pumpclear':o.key.endsWith('R')?'outerstack':'outerleft';
 if(pivotFitPart(o))return o.key.endsWith('R')?'axlepivots':'axlepivotleft';
 if(hardwarePart(o))return o.group==='Pivot hardware'?'pivotlocks':'rearhardware';
 if(mountStudy(o))return o.key.endsWith('R')?'mountcheck':'mountleft';
 if(trailingPart(o))return o.key.endsWith('R')?'arms':'armleft';
 if(wheelEnd(o))return o.key.endsWith('R')?'endright':'wheelends';
 if(kitPart(o))return 'shimkit';
 if(/^Fit[EUR]/.test(o.key))return 'corrected';
 if(strutPart(o))return 'strut';
 if(tubStudy(o))return 'tubparts';
 if(registered(o))return 'datums';
 if(rearMount(o))return 'transmount';
 if(support(o))return o.key==='MountWall'?'lowerwall':'carrier';
 if(airPart(o))return 'cooling';
 if(o.group==='GA cooler')return 'cooler';
 if(o.base)return assembled(o)?'service':'baseline';
 if(o.key==='Fullseat')return 'seat';if(o.key==='SeatFoam')return 'foam';
 if(o.group==='Curved skins')return 'skins';if(o.key==='StockRoller')return 'roller';
 return o.group;
}
let listed=[];
function selectPart(o){pick=o;if(o)$('detailSource').value='part';return show()}
function listing(){
 let q=$('query').value.toLowerCase().replace(/[ .-]/g,''),shown=$('filter').value==='view'?active:catalog;
 let entries=shown.filter(matches).filter(o=>[o.key,o.name,o.row,o.number,o.group,...(o.occurrences||[])].join(' ').toLowerCase().replace(/[ .-]/g,'').includes(q));
 $('total').textContent=entries.length+' / '+catalog.length;
 const list=$('list'),scroll=list.scrollTop;
 if(entries.length===listed.length&&entries.every((o,i)=>o===listed[i])){
  entries.forEach((o,i)=>list.children[i].classList.toggle('on',pick===o));
  return;
 }
 listed=entries;list.replaceChildren();
 for(const o of entries){
 const button=document.createElement('button'),line=document.createElement('span');
 line.textContent=(hidden.has(o)?'Hidden · ':'')+o.key+'   /   '+o.row+' · '+o.category;
 button.append(line,document.createTextNode(o.name));button.classList.toggle('on',pick===o);
 button.onclick=()=>{if(!active.includes(o)){previousGroup=null;G.value=viewFor(o);solo=false;hidden.clear();$('range').value=0;pose()}selectPart(o)};
 button.ondblclick=()=>{pick=o;solo=true;pose();show()};list.appendChild(button)}
 if(!entries.length)list.textContent='No matching parts';
 list.scrollTop=scroll;
}
async function show(){
 clearHover();hitValid=false;
 const id=++seq;ready=false;
 const [name,test,hint]=views[G.value];
 const spring=strutViews.includes(G.value),tub=tubViews.includes(G.value)||wheelTest(),bench=G.value==='cooler',air=airViews.includes(G.value)||coolingGroups.includes(G.value),mount=carrierViews.includes(G.value),rear=rearMountViews.includes(G.value),datum=datumViews.includes(G.value),raw='https://raw.githubusercontent.com/TK0130/Open-914/refs/heads/'+branch+'/cad/';
 const study=serviceStudies[G.value],tray=Object.keys(petTrays).find(t=>'pet'+t.toLowerCase()===G.value);
 $('native').href=raw+(study?'ga/'+study[0]+'.FCStd':sparkViews[G.value]?'ga/'+sparkNative(G.value)+'.FCStd':G.value==='service'?'ga/InductionDrive.FCStd':loopViews.includes(G.value)?(G.value==='fuelloop'?'ga/FuelLoop.FCStd':'ga/LoopFit.FCStd'):airStudies.includes(G.value)?(G.value==='airbox'?'ga/AirBox.FCStd':'ga/BreathingFit.FCStd'):flowViews.includes(G.value)?(G.value==='flowfit'?'ga/FlowFit.FCStd':'ga/HeaterFlow.FCStd'):inletViews.includes(G.value)?(G.value==='throttle'?'ga/Throttle.FCStd':G.value==='induction'?'ga/Induction.FCStd':'ga/IntakeFit.FCStd'):jetViews.includes(G.value)?(G.value==='injection'?'ga/InjectionFit.FCStd':'ga/Injection.FCStd'):guideViews.includes(G.value)?(G.value==='branchfit'?'ga/BranchFit.FCStd':'ga/HeatGuides.FCStd'):G.value==='fuelrails'?'ga/FuelRails.FCStd':dashViews.includes(G.value)||G.value==='dashboard'?(G.value==='dashstrip'?'ga/DashSeal.FCStd':'ga/DashFit.FCStd'):hangerViews.includes(G.value)?(['service','hangerdrive','newexhaust','rearplumbing','pumpmount','pumpclips'].includes(G.value)?'ga/HangerDrive.FCStd':hardwareView()?'ga/PumpHardware.FCStd':'ga/HungExhaust.FCStd'):connectionViews.includes(G.value)?(['service','connections','fuelplumbing','shifttravel'].includes(G.value)?'ga/ConnectedDrive.FCStd':G.value==='shiftoriginal'?'ga/ExhaustDrive.FCStd':'ga/RearConnections.FCStd'):exhaustViews.includes(G.value)?(['service','exhaustdrive','exhaustfit','primaries','fuelrear'].includes(G.value)?'ga/ExhaustDrive.FCStd':'ga/GAExhaust.FCStd'):retroViews.includes(G.value)?(['servicedrive','shiftrod'].includes(G.value)?'ga/ServiceDrive.FCStd':'ga/EngineServices.FCStd'):supportViews.includes(G.value)?(G.value==='supportdrive'?'ga/SupportDrive.FCStd':'ga/PowerSupports.FCStd'):circuitViews.includes(G.value)?(G.value==='bladeparts'?'ga/WiperSweep.FCStd':'ga/CircuitFit.FCStd'):serviceViews.includes(G.value)?(['cowlbay','wiperfit','washer','fuelfit'].includes(G.value)?'ga/CowlBay.FCStd':'ga/CowlServices.FCStd'):fuelViews.includes(G.value)?(['fuelbay','fuelmount','fuelcheck','fuelshaft'].includes(G.value)?'ga/FuelBay.FCStd':'ga/FuelTank.FCStd'):liftViews.includes(G.value)?(lifting()?'ga/LampFit.FCStd':'ga/LampMount.FCStd'):spareViews.includes(G.value)?(['sparefit','stowcompare'].includes(G.value)?'ga/SpareBay.FCStd':'ga/SpareFit.FCStd'):bayViews.includes(G.value)?(['lampwell','baybrace'].includes(G.value)?'ga/FrontBay.FCStd':'ga/FrontBayFit.FCStd'):G.value==='tracehinge'?'ga/HingeTrace.FCStd':G.value==='nosecheck'?'ga/NoseCheck.FCStd':traceViews.includes(G.value)?'ga/TraceMotion.FCStd':noseViews.includes(G.value)?(['nosebare','noseplug'].includes(G.value)?'ga/NosePanel.FCStd':'ga/NoseFit.FCStd'):opening()?'ga/HoodMotion.FCStd':releaseViews.includes(G.value)?'ga/Release.FCStd':hoodViews.includes(G.value)?(G.value==='drains'?'ga/DrainFit.FCStd':['hood','hoodbed','gutterfit'].includes(G.value)?'ga/HoodFit.FCStd':'ga/HoodDetail.FCStd'):gutterViews.includes(G.value)?(['gutter','divider'].includes(G.value)?'ga/GutterFit.FCStd':'ga/Gutter.FCStd'):bogeViews.includes(G.value)?'ga/Boge.FCStd':swayViews.includes(G.value)?(['sway','swayjoint'].includes(G.value)?'ga/SwayComparison.FCStd':'ga/RearSway.FCStd'):hardwareViews.includes(G.value)?'ga/RearHardware.FCStd':jigViews.includes(G.value)?(G.value==='mountpair'?'ga/Mounts.FCStd':'ga/MountComparison.FCStd'):armViews.includes(G.value)?(G.value==='armrail'?'ga/ArmRail.FCStd':G.value==='armfit'?'ga/PivotComparison.FCStd':['arms','armleft'].includes(G.value)?'ga/TrailingArms.FCStd':'ga/Arms.FCStd'):['endstack','enddisc'].includes(G.value)?'ga/RearCorner.FCStd':endViews.includes(G.value)?'ga/WheelEnds.FCStd':kitViews.includes(G.value)?'ga/ShimKit.FCStd':corrected()?'ga/BodyFit.FCStd':wheelTest()?'ga/RearWheelCheck.FCStd':spring?'ga/Strut.FCStd':tub?'ga/CabinDrive.FCStd':datum?'ga/MountedDrive.FCStd':rear?'ga/Transmission.FCStd':mount?'ga/Carrier.FCStd':air?'ga/Cooling.FCStd':bench?'ga/Cooler.FCStd':'master/Open914.FCStd');
 $('step').href=G.value==='service'?'https://github.com/TK0130/Open-914/releases/download/1974-us-2026-12-28/Open914-complete.step':raw+(study?'ga/'+study[1]+'.step':sparkViews[G.value]?'ga/'+sparkViews[G.value]+'.step':loopViews.includes(G.value)?'ga/FuelLoop.step':airStudies.includes(G.value)?(G.value==='airbox'?'ga/AirBox.step':'ga/AirControls.step'):flowViews.includes(G.value)?'ga/HeaterFlow.step':inletViews.includes(G.value)?(G.value==='throttle'?'ga/Throttle.step':'ga/Induction.step'):jetViews.includes(G.value)?'ga/Injection.step':guideViews.includes(G.value)?'ga/HeatGuides.step':G.value==='fuelrails'?'ga/FuelRails.step':dashViews.includes(G.value)||G.value==='dashboard'?(G.value==='dashstrip'?'ga/DashSeal.step':'cabin/Cabin.step'):hangerViews.includes(G.value)?(hardwareView()?'ga/PumpHardware.step':'ga/HungExhaust.step'):connectionViews.includes(G.value)?(G.value==='shiftoriginal'?'ga/EngineServices.step':'ga/RearConnections.step'):exhaustViews.includes(G.value)?'ga/GAExhaust.step':retroViews.includes(G.value)?'ga/EngineServices.step':supportViews.includes(G.value)?'ga/PowerSupports.step':circuitViews.includes(G.value)?(['sweep','bladeparts'].includes(G.value)?'ga/WiperSweep.step':'ga/FrontCircuits.step'):serviceViews.includes(G.value)?'ga/CowlServices.step':fuelViews.includes(G.value)?'ga/FuelTank.step':liftViews.includes(G.value)?'ga/LampMount.step':spareViews.includes(G.value)?'ga/SpareFit.step':bayViews.includes(G.value)?'ga/FrontBay.step':traceViews.includes(G.value)?'ga/HingeTrace.step':noseViews.includes(G.value)?'ga/NosePanel.step':releaseViews.includes(G.value)?'ga/Release.step':hoodViews.includes(G.value)?'ga/HoodDetail.step':gutterViews.includes(G.value)?'ga/Gutter.step':bogeViews.includes(G.value)?'ga/Boge.step':swayViews.includes(G.value)?'ga/RearSway.step':hardwareViews.includes(G.value)?'ga/RearHardware.step':jigViews.includes(G.value)?'ga/Mounts.step':armViews.includes(G.value)?'ga/Arms.step':endViews.includes(G.value)?'ga/WheelEnds.step':kitViews.includes(G.value)?'ga/ShimKit.step':corrected()?(G.value==='archfit'?'ga/Arches.step':['corrected','doorstations'].includes(G.value)?'ga/Skins.step':'ga/Returns.step'):wheelTest()?'fitments/Road.step':spring?'ga/Strut.step':tub?'ga/Tub.step':datum?'ga/Datums.step':rear?'ga/Transmission.step':mount?'ga/Carrier.step':air?'ga/Cooling.step':bench?'ga/Cooler.step':'master/Open914.step.gz');
 $('guide').href=base+(study?'/cad/ga/README.md#'+study[2]:sparkViews[G.value]?'/cad/ga/README.md#ga-ignition-and-vacuum':G.value==='service'||airStudies.includes(G.value)?'/cad/ga/README.md#ga-air-cleaner-and-controls':loopViews.includes(G.value)?'/cad/ga/README.md#ga-fuel-loop':flowViews.includes(G.value)?'/cad/ga/README.md#heater-air-path':inletViews.includes(G.value)?'/cad/ga/README.md#ga-induction':jetViews.includes(G.value)?'/cad/ga/README.md#ga-injectors-and-regulator':guideViews.includes(G.value)?'/cad/ga/README.md#lower-heater-branches':G.value==='fuelrails'?'/cad/ga/README.md#d-jet-fuel-distributors':dashViews.includes(G.value)?'/cad/ga/README.md#windshield-and-instrument-hood':hangerViews.includes(G.value)?'/cad/ga/README.md#ga-hanger-and-pump-hardware':connectionViews.includes(G.value)?'/cad/ga/README.md#rear-connections-and-shift-travel':exhaustViews.includes(G.value)?'/cad/ga/README.md#ga-exhaust-and-fuel-filter':retroViews.includes(G.value)?'/cad/ga/README.md#rear-services':supportViews.includes(G.value)?'/cad/ga/README.md#installed-engine-and-gearbox-supports':circuitViews.includes(G.value)?'/cad/ga/README.md#wiper-sweep-and-front-circuits':serviceViews.includes(G.value)?'/cad/ga/README.md#front-compartment-services':fuelViews.includes(G.value)?'/cad/ga/README.md#fuel-tank-and-filler':liftViews.includes(G.value)?'/cad/ga/README.md#headlamp-mounts-and-travel':spareViews.includes(G.value)?'/cad/ga/README.md#front-tow-bracket-and-spare-wheel':bayViews.includes(G.value)?'/cad/ga/README.md#front-trunk-floor-and-lamp-wells':traceViews.includes(G.value)?'/cad/ga/README.md#hinge-profile':noseViews.includes(G.value)?'/cad/ga/README.md#front-cross-panel':opening()?'/cad/ga/README.md#hood-opening':releaseViews.includes(G.value)?'/cad/ga/README.md#lower-hood-lock':hoodViews.includes(G.value)?'/cad/ga/README.md#front-lid-hardware':gutterViews.includes(G.value)?'/cad/ga/README.md#front-trunk-seals':bogeViews.includes(G.value)?'/cad/ga/README.md#boge-rear-dampers':swayViews.includes(G.value)?'/cad/ga/README.md#rear-stabilizer':hardwareViews.includes(G.value)?'/cad/ga/README.md#rear-suspension-hardware':jigViews.includes(G.value)?'/cad/ga/README.md#rear-mount-study':armViews.includes(G.value)?'/cad/ga/README.md#trailing-arms':endViews.includes(G.value)?'/cad/ga/README.md#rear-bearing-carriers':kitViews.includes(G.value)?'/cad/ga/README.md#rear-alignment-hardware':corrected()?'/cad/ga/README.md#body-registration':spring||wheelTest()?'/cad/ga/README.md#rear-wheel-validation':tub?'/cad/ga/README.md#cabin-registration':datum?'/cad/ga/README.md#mounting-datums':rear?'/cad/ga/README.md#rear-transmission-mounts':mount?'/cad/ga/README.md#engine-support':air?'/cad/ga/README.md#air-cooling':bench?'/cad/ga/README.md#oil-cooler':'/cad/master/README.md');
 if(tray){
  $('native').href=raw+'catalog/'+tray+'.FCStd';
  $('step').href=raw+'catalog/'+tray+'.step';
  $('guide').href=base+'/cad/catalog/index.md#'+petTrays[tray][0].toLowerCase().replaceAll(' ','-');
 }
 active=solo&&pick?[pick]:catalog.filter(o=>test(o)&&matches(o)&&!hidden.has(o));
 $('report').href=gh+'/issues/new?'+new URLSearchParams({
  title:'[Fit report] '+(pick?pick.key+' '+pick.name:''),
  body:'Part and BOM row: '+(pick?pick.key+' '+pick.row+' '+pick.number:'')+'\nCAD revision or file: \nVehicle year, market, side and part markings: \nOriginal or replacement: \nReference points, tools and uncertainty: \nMeasured vs CAD (mm): \nFit result or mismatch: \nPhotos or scan and permission to share: '
 });
 const cycling=cycleViews.includes(G.value);
 $('angleControl').hidden=solo||!(cycling||['crank','piston','bankcrank'].includes(G.value));
 $('valvePanel').hidden=solo||!cycling;
 updateCycle();
 $('title').textContent=solo?pick.name:name;$('hint').textContent=hint;
 $('visible').textContent=active.length+' / '+catalog.filter(test).length+' shown';
 $('label').textContent=pick?pick.key+' · '+pick.name:'Select a component';
 $('meta').textContent=pick?[pick.category,pick.row,pick.number,pick.group,pick.size.join(' × ')+' mm'].filter(Boolean).join('   /   '):'Click the model or search the parts list.';
 $('isolate').disabled=!pick||solo;$('hide').disabled=!pick||solo||active.length<2;$('back').disabled=!solo;
 $('shaftControl').hidden=!shiftStudy()||solo;
 $('sliderTitle').textContent=flexView()||G.value==='clipbail'?'Rotate bail':pulling()?'Pull tube':shiftStudy()?'Ball travel':wiping()?'Crank':opening()?'Opening':wheelTest()?'Camber':trialView()?'Move aft':'Explode';
 $('trialReadout').hidden=(!pulling()&&!shiftStudy()&&!trialView()&&!wheelTest()&&!opening()&&!wiping())||solo;
 $('range').max=hxMoves()?hxMoves().length-1:flexView()?pivotPoses.length-1:accessTrials[accessKey()]?accessTrials[accessKey()].length-1:clipAccess()?clipPath.length-1:G.value==='clipbail'?clipBail.length-1:G.value==='railpull'?railPull.length-1:G.value==='linkpull'?linkPull.length-1:G.value==='gridpull'?gridStops.length-1:pulling()?2:shiftStudy()?4:wiping()?wiperMotion.poses.length-1:opening()?lidStudy().poses.length-1:wheelTest()?50:trialView()?carrierTravel.dx:300;
 updateScopes();
 $('range').disabled=active.length<2;$('restore').disabled=!hidden.size;
 listing();inspect.follow();
 try{
 const todo=active.concat(flexView()?Object.values(flexShapes()):[]).filter(o=>!o.vao);
 for(let i=0;i<todo.length;i+=12){
 if(id!==seq)return;
 $('loading').hidden=false;$('loading').textContent='Preparing geometry · '+i+' / '+todo.length;
 await Promise.all(todo.slice(i,i+12).map(o=>o.task||(o.task=unpack(o))))}
 if(id!==seq)return;
 ready=true;
 if(!active.length){
  gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  $('loading').textContent=catalog.some(matches)?'No matches in this view. Choose a different assembly or clear the category.':'No parts have this classification yet. See the contribution guide to submit evidence.';
  $('loading').hidden=false;
 }else{$('loading').hidden=true;draw()}
 }catch(e){problem(e)}
}
$('crankAngle').oninput=()=>{updateCycle();draw()};
function change(){
 scopeView='';scope.value='';
 // pose() calls draw(). Wait for show() to replace the previous selection
 // before applying the new view's component-specific offsets.
 ready=false;
 const cycle=cycleViews.includes(G.value);
 $('crankAngle').max=cycle?720:360;$('crankAngle').step=cycle ? .5 : 1;
 $('crankAngle').value=G.value==='railhead'?70.5:['covertravel','boxstroke'].includes(G.value)?465:cycle?360:0;updateCycle();
 solo=false;pick=null;hidden.clear();$('range').value=0;$('query').value='';
 if(shiftStudy()){$('range').value=2;$('shaftOffset').value=0;pose(.39,-.88)}
 else if(['gahanger','coverposts','jointpair'].includes(G.value))pose(1.39,.18);
 else if(G.value==='newexhaust'||G.value==='hangerdrive')pose(.55,-.87);
 else if(G.value==='hanger'||G.value==='hangerfit')pose(1.36,.28);
 else if(['dashglass','dashback'].includes(G.value))pose(-1.37,.53);
 else if(['covertravel','boxstroke'].includes(G.value))pose(3.44,.17);
 else if(G.value==='boxseat')pose(-.68,.4);
 else if(G.value==='boxpress')pose(-1.14,.62);
 else if(G.value==='boxarms')pose(-1.38,-.74);
 else if(G.value==='porthead')pose(-.28,.31);
 else if(G.value==='cliphead')pose(-.36,-.21);
 else if(G.value.startsWith('pet'))pose(0,1.22);
 else if(G.value==='heatcut')pose(-1.43,.12);
 else if(G.value==='heatjoint')pose(-.67,.62);
 else if(G.value==='heaterduct')pose(-1.13,.48);
 else if(G.value==='heatpair')pose(-.44,.8);
 else if(G.value==='thermalfit')pose(-.94,-.58);
 else if(heatHand())pose(heatHand()==='R'?2.4:-.72,-.29);
 else if(hxMoves())pose(hxTag()[2]==='R'?1.85:-1.28,-.68);
 else if(flexView())pose(-.69,-.32);
 else if(G.value==='accessfit')pose(-.96,-.67);
 else if(accessTrials[accessKey()])pose(accessKey()[2]==='R'?1.85:-1.28,-.68);
 else if(G.value==='pivotfit')pose(-.81,.36);
 else if(G.value==='clipfit')pose(-.81,.36);
 else if(G.value==='clipwire')pose(-.32,-.37);
 else if(['clipcover','clipbail'].includes(G.value))pose(-.68,.35);
 else if(G.value==='clippull')pose(1.85,-.39);
 else if(G.value==='clipsection')pose(1.33,.28);
 else if(G.value==='railhead')pose(-.45,.24);
 else if(G.value==='railfit')pose(-.81,.36);
 else if(G.value==='railbox')pose(-1.02,.33);
 else if(G.value==='railcycle')pose(-1.12,.32);
 else if(G.value==='railpull')pose(1.85,-.39);
 else if(G.value==='railarm')pose(1.13,-.42);
 else if(G.value==='linkcycle')pose(-1.12,.32);
 else if(G.value==='linkhead')pose(-.36,.26);
 else if(G.value==='linkfit'||G.value==='linkarms')pose(-.81,.36);
 else if(G.value==='linkpull')pose(1.85,-.39);
 else if(G.value==='slopehead')pose(-.36,.26);
 else if(G.value==='slopefit')pose(-.8,.42);
 else if(G.value==='slopecycle')pose(-1.19,.28);
 else if(G.value==='gridmount')pose(2.85,.31);
 else if(G.value==='gridlimit')pose(1.02,-.43);
 else if(G.value==='gridfit')pose(-.71,.48);
 else if(pulling())pose(2.85,-.28);
 else if(G.value==='portguides')pose(-1.12,.48);
 else if(G.value==='shaftbench')pose(-.94,.72);
 else if(G.value==='shaftclash')pose(2.52,-.47);
 else if(['portfit','boxfit'].includes(G.value))pose(-.71,.47);
 else if(G.value==='valveone')pose(-1.37,.35);
 else if(G.value==='camphase')pose(-.47,.76);
 else if(G.value==='valvecycle')pose(-1.18,.62);
 else if(G.value==='bankheater')pose(-1.42,-.51);
 else if(G.value==='bankrod')pose(-1.35,.23);
 else if(bankServiceViews.includes(G.value))pose(-1.07,.87);
 else if(['banklayout','bankinlet'].includes(G.value))pose(Math.PI/2,Math.PI/2);
 else if(G.value==='bankout')pose(-.63,-.79);
 else if(['bankcrank','bankfit'].includes(G.value))pose(-.99,.91);
 else if(G.value==='bankbarrel')pose(-.41,.44);
 else if(['breatherfit','revisedair'].includes(G.value))pose(-.93,.98);
 else if(G.value==='oilpath')pose(-2.14,.58);
 else if(['towercase','freshplenum'].includes(G.value))pose(-.92,.66);
 else if(['plugreview','vaporlines'].includes(G.value))pose(-.55,1.03);
 else if(['plugbank','plugtin','fillerfit'].includes(G.value))pose(2.45,.48);
 else if(['axleinner','axleouter','pivotthreads'].includes(G.value))pose(G.value==='axleinner'?1.05:2.12,.29);
 else if(['axlepivots','axlepivotleft'].includes(G.value))pose(G.value==='axlepivots'?-.48:2.7,-.36);
 else if(['outerstack','outerleft'].includes(G.value))pose(G.value==='outerstack'?2.58:.56,-.59);
 else if(G.value==='outerbolt')pose(.46,-.24);
 else if(['brakefit','brakemodule','shields','steelrear'].includes(G.value))pose(-.66,-.29);
 else if(G.value==='brakeleft')pose(-2.48,-.29);
 else if(['koni','konifront','konirear'].includes(G.value))pose(-1.36,.19);
 else if(['brakecircuit','tunnelpipe'].includes(G.value))pose(-1.22,.88);
 else if(['proportioning','banjo','hoseend','brakeunion'].includes(G.value))pose(1.02,.43);
 else if(['frontlines','rearlines'].includes(G.value))pose(-.39,.72);
 else if(['fronthose','frontbrakehoser','rearhose','rearbrakehoser'].includes(G.value))pose(1.09,.38);
 else if(['brakesupply','brakefeed'].includes(G.value))pose(-.42,-.18);
 else if(['brakemaster','pushrod','inletseats','jarstrap'].includes(G.value))pose(-.29,.39);
 else if(['brakejar','fillerbasket','warningcontact'].includes(G.value))pose(-.72,.54);
 else if(['handrelease','ratchet','pushbutton'].includes(G.value))pose(-.25,-.25);
 else if(['parkyoke','parkfork','parkboots','parkcables'].includes(G.value))pose(-.24,-.68);
 else if(['newcal','parkbrake','adjusters','bleeders'].includes(G.value))pose(-1.03,-.55);
 else if(['rearcaliper','calbody','calpiston'].includes(G.value))pose(-1.04,-.48);
 else if(['calleft','calbore'].includes(G.value))pose(-2.16,-.43);
 else if(['caldisc','calrim'].includes(G.value))pose(-.68,-.29);
 else if(['rearbrakes','padpins'].includes(G.value))pose(-1.02,-.52);
 else if(G.value==='padleft')pose(-2.18,.45);
 else if(G.value==='padface')pose(-.36,-.22);
 else if(G.value==='padcompare')pose(-.91,.27);
 else if(['padright','paddisc'].includes(G.value))pose(G.value==='padright'?-.58:-2.56,-.39);
 else if(['fittedcar','brakecar','rearcar'].includes(G.value))pose(2.42,-.36);
 else if(G.value==='rearmodule')pose(-.63,-.6);
 else if(G.value==='pumpclear')pose(-.46,-.23);
 else if(serviceStudies[G.value])pose(-.91,.36);
 else if(sparkViews[G.value])pose(['sparkfit','vacuum','ignition','plugleads'].includes(G.value)?-.62:-.94,['sparkfit','vacuum','ignition','plugleads'].includes(G.value)?1.08:.44);
 else if(airStudies.includes(G.value)||loopViews.includes(G.value))pose(G.value==='linkage'?1.1:-.69,G.value==='linkage' ? .36 : .66);
 else if(flowViews.includes(G.value))pose(-2.25,-.45);
 else if(inletViews.includes(G.value))pose(G.value==='retainer' ? .35 : -.62,G.value==='throttle' ? .86 : .48);
 else if(jetViews.includes(G.value))pose(G.value==='injector' ? .63 : -.36,.32);
 else if(guideViews.includes(G.value))pose(G.value==='branchfit'?-2.18:.74,G.value==='branchfit' ? .13 : -.56);
 else if(G.value==='fuelrails')pose(-.28,.81);
 else if(G.value==='dashstrip')pose(-.18,.51);
 else if(G.value==='dashboard')pose(1.66,.24);
 else if(G.value==='instruments')pose(1.58,.05);
 else if(G.value==='dashpanel')pose(1.55,.03);
 else if(wheelTest()){$('range').value=30;pose(['railcheck','newrail'].includes(G.value)?1.55:.52,.18)}
 else if(G.value==='corrected')pose(0,.03);
 else if(G.value==='doorstations')pose(-.4,.45);
 else if(G.value==='consolefit')pose(-.69,-.46);
 else if(G.value==='archfit')pose(.53,.34);
 else if(G.value==='arms')pose(2.75,.69);
 else if(G.value==='armleft')pose(-.4,.69);
 else if(['hood','hoodframe'].includes(G.value))pose(-1.55,-1.33);
 else if(G.value==='hoodhinge')pose(.29,.49);
 else if(['crosspanel','nosebare'].includes(G.value))pose(-1.38,.21);
 else if(G.value==='baycable')pose(2.15,.89);
 else if(['frontbay','baypan'].includes(G.value))pose(1.19,1.05);
 else if(G.value==='baybrace')pose(.51,1.17);
 else if(G.value==='lampwell')pose(-.83,.82);
 else if(G.value==='lampfit')pose(-.74,.46);
 else if(G.value==='nosecheck')pose(-1.11,.58);
 else if(G.value==='noseplug')pose(-.63,.34);
 else if(G.value==='lockseat')pose(1.27,.28);
 else if(G.value==='tracehinge')pose(2.83,.49);
 else if(lifting()){$('range').value=lampMotion.poses.length-1;pose(G.value==='liftpair'?-1.27:-.87,.38)}
 else if(G.value==='pivotinner')pose(-.24,.39);
 else if(G.value==='pivotouter')pose(2.93,.35);
 else if(G.value==='liftpod')pose(-1.11,-.58);
 else if(G.value==='towfit')pose(-.53,-.57);
 else if(['gaexhaust','primaries','leftheat','rightheat'].includes(G.value))pose(-.70,.82);
 else if(['exhaustdrive','exhaustfit'].includes(G.value))pose(.48,-1.07);
 else if(G.value==='muffler')pose(-1.16,.45);
 else if(G.value==='fuelrear')pose(-.74,.65);
 else if(G.value==='shiftrod')pose(-.76,-.66);
 else if(G.value==='pumpfit')pose(-.57,-.74);
 else if(G.value==='rearflow')pose(-.88,.42);
 else if(G.value==='servicedrive')pose(-.59,-.86);
 else if(G.value==='supportdrive')pose(-.52,-.91);
 else if(G.value==='powerfix')pose(-.85,.55);
 else if(G.value==='enginebar'||G.value==='barsolo')pose(-1.34,.27);
 else if(G.value==='gearfix'||G.value==='gearinsert')pose(1.04,-.78);
 else if(G.value==='sweep'){$('range').value=0;pose(-1.57,.82)}
 else if(G.value==='fuelrun')pose(.19,-1.12);
 else if(G.value==='drainfit')pose(1.3,.21);
 else if(circuitViews.includes(G.value))pose(-1.12,G.value==='tankloops'?-.76:.86);
 else if(wiping()){$('range').value=0;G.value==='wipers'?pose(1.23,.85):pose(1.34,-.86)}
 else if(G.value==='fuelfit')pose(-.61,-.65);
 else if(serviceViews.includes(G.value))pose(-1.26,G.value==='cowlbay'?1.04:G.value==='pipes'?.23:.65);
 else if(G.value==='fuelshaft')pose(1.25,-.72);
 else if(G.value==='fuelcheck')pose(-.12,.31);
 else if(fuelViews.includes(G.value))pose(-1.3,G.value==='fuelbay'?1.03:.68);
 else if(spareViews.includes(G.value))pose(-1.2,G.value==='stowcompare'?.32:.92);
 else if(opening()){$('range').value=lidStudy().poses.findIndex(p=>p.angle===(G.value==='hoodtrace'?62:60));pose(-.53,.27)}
 else if(['lowerlock','lockpair'].includes(G.value))pose(1.31,.30);
 else if(G.value==='pullroute')pose(-.4,1.02);
 else if(G.value==='springend')pose(2.83,.49);
 else if(G.value==='hoodsprings')pose(-1.39,.82);
 else if(G.value==='hoodlatch')pose(-1.12,-.72);
 else if(G.value==='drains')pose(-1.32,-.52);
 else if(G.value==='drainpipe')pose(-.58,.46);
 else if(['gutterfit','hoodbed'].includes(G.value))pose(-1.43,.96);
 else if(G.value==='sealprofile')pose(-.38,.24);
 else if(gutterViews.includes(G.value))pose(-1.43,1.03);
 else if(G.value==='damperfoot')pose(.48,.35);
 else if(bogeViews.includes(G.value))pose(-1.15,.22);
 else if(G.value==='sway')pose(-1.36,.88);
 else if(G.value==='swaybar')pose(-pi/2,pi/2);
 else if(G.value==='swayjoint')pose(1.04,.32);
 else if(['swaylinks','swaysocket'].includes(G.value))pose(.64,.38);
 else if(swayViews.includes(G.value))pose(-.57,-.52);
 else if(G.value==='shocknut')pose(-.92,.48);
 else if(['pinball','shockpin'].includes(G.value))pose(-.36,.29);
 else if(hardwareViews.includes(G.value))pose(-.34,.88);
 else if(G.value==='mountprofile')pose(.05,-.13);
 else if(G.value==='mountpad')pose(2.4,-.63);
 else if(G.value==='mountboss')pose(2.68,-.24);
 else if(jigViews.includes(G.value))pose(G.value==='mountleft'?2.81:.33,-.53);
 else if(G.value==='armrail')pose(.16,-.55);
 else if(G.value==='armbox')pose(.47,-.58);
 else if(G.value==='armbracket')pose(.8,-.77);
 else if(armViews.includes(G.value))pose(2.05,.53);
 else if(G.value==='endright'||G.value==='enddisc')pose(2.58,.32);
 else if(endViews.includes(G.value))pose(-.56,.32);
 else if(G.value==='shimkit')pose(-.13,1.19);
 else if(G.value==='camshims')pose(0,1.35);
 else if(G.value==='cambolt')pose(-1.18,.42);
 else if(G.value==='camplug')pose(.78,-.61);
 else if(strutViews.includes(G.value))pose(-.63,G.value==='struthead'||G.value==='strutbearing'?.4:.12);
 else if(G.value==='tubfit')pose(-.88,.68);
 else if(G.value==='tubseat')pose(.015,.045);
 else if(G.value==='tubports')pose(1.12,.49);
 else if(G.value==='tubsides')pose(-.44,.79);
 else if(G.value==='tubpan'||G.value==='tubparts')pose(-1.07,1.02);
 else if(G.value==='mounted')pose(-.52,-.94);
 else if(G.value==='datums'||G.value==='datumbody')pose(2.13,.76);
 else if(G.value==='mountcompare')pose(-2.77,-.48);
 else if(G.value==='casepads')pose(-2.07,-.31);
 else if(G.value==='datumwall')pose(-.16,.07);
 else if(G.value==='transmount')pose(1.27,-.42);
 else if(G.value==='transend')pose(-.52,.34);
 else if(G.value==='transcore')pose(.37,-1.03);
 else if(G.value==='fork')pose(-1.15,.71);
 else if(G.value==='tailfit')pose(-.91,-.34);
 else if(G.value==='tailfloor')pose(.62,-.64);
 else if(G.value==='mountfit')pose(-.46,-1.14);
 else if(G.value==='wallfit')pose(.23,-.58);
 else if(G.value==='lowerwall')pose(1.24,.37);
 else if(G.value==='outermount')pose(-.78,.81);
 else if(carrierViews.includes(G.value))pose(-1.31,.34);
 else if(G.value==='airspace')pose(.18,.28);
 else if(G.value==='tin')pose(-.56,1.04);
 else if(G.value==='flaps'||G.value==='thermostat')pose(-.42,.39);
 else if(airViews.includes(G.value))pose(-1.17,G.value==='airfit'?.56:.34);
 else if(G.value==='cooler')pose(1.13,.93);
 else if(G.value==='oil'||G.value==='oilfit')pose(-2.19,-.72);
 else if(G.value==='oilpump')pose(1.02,.33);
 else if(G.value==='pumppair')pose(1.05,.36);
 else if(G.value==='oilfilter')pose(-1.86,.58);
 else if(G.value==='strainer')pose(-.32,.45);
 else if(G.value==='sender')pose(-.49,-.87);
 else if(G.value==='pressure')pose(-.79,-.57);
 else if(G.value==='timing')pose(-.98,.48);
 else if(G.value==='camshaft')pose(-.45,.36);
 else if(G.value==='camgears')pose(-1.24,.12);
 else if(G.value==='pushrods')pose(-.94,.66);
 else if(G.value==='follower')pose(1.32,.39);
 else if(G.value==='rockerarms')pose(-.34,-.43);
 else if(G.value==='rockerfit')pose(-.22,.24);
 else if(G.value==='engine')pose(-.72,.52);
 else if(G.value==='crank')pose(-.52,.91);
 else if(G.value==='piston')pose(.84,.68);
 else if(G.value==='gahead'||G.value==='chambers')pose(.21,.25);
 else if(G.value==='valves')pose(2.79,.47);
 else if(G.value==='intake'||G.value==='exhaust')pose(1.32,.49);
 else if(G.value==='locks')pose(2.24,.6);
 else if(G.value==='gabank')pose(2.62,.49);
 else if(G.value==='gacase')pose(.77,.58);
 else if(G.value==='flywheel')pose(-.97,.36);
 else if(G.value==='powertrain'||G.value==='drivetrain')pose(-1.13,.62);
 else if(G.value==='transaxle')pose(-.63,.42);
 else if(G.value==='diff')pose(.53,.29);
 else if(G.value==='clutch')pose(1.09,.36);
 else if(G.value==='shaft')pose(-1.04,.32);
 else if(G.value==='cvjoint'||G.value==='cvcore')pose(.55,.31);
 else if(['rearhub','rearfit','rearbearing'].includes(G.value))pose(-.57,.34);
 else if(G.value==='lower')pose(2.19,.91);
 else if(['pedals','boards'].includes(G.value))pose(1.83,.35);
 else if(G.value==='shifter')pose(.31,.31);
 else if(G.value==='tunnel')pose(.48,.62);
 else if(G.value==='handbrake')pose(pi+.24,.36);
 else if(G.value==='runners')pose(-.66,.77);
 else if(['release','winder'].includes(G.value))pose(pi-.41,.28);
 else if(G.value==='grab')pose(.42,.28);
 else if(G.value==='doorleft')pose(pi-.28,.21);
 else if(G.value==='doorright')pose(.26,.21);
 else if(G.value==='cockpit')pose(1.89,.56);
 else if(G.value==='windshield')pose(-.93,.47);
 else if(G.value==='frontpan')pose(-1.29,1.15);
 else if(G.value==='rearpan')pose(1.39,1.14);
 else if(G.value==='footwell')pose(2.15,.46);
 else if(G.value==='sillshell')pose(-.08,.21);
 else if(G.value==='rockers')pose(-.31,-.57);
 else if(G.value==='leftsill')pose(-.29,.30);
 else if(G.value==='rightsill')pose(pi-.29,.30);
 else if(G.value==='jackpoint')pose(-.79,.42);
 else if(G.value==='sillend')pose(-.51,.38);
 else if(G.value==='sillpin'||G.value==='sillbase')pose(-.52,-.46);
 else if(G.value==='hatch')pose(1.45,1.10);
 else if(G.value==='hatchunder')pose(1.36,-1.13);
 else if(G.value==='rain')pose(1.24,-.77);
 else if(G.value==='rearbumper')pose(1.19,.31);
 else if(G.value==='bumperback')pose(-1.36,.42);
 else if(G.value==='cowl')pose(-1.25,.90);
 else if(G.value==='cowlfit')pose(-1.27,.89);
 else if(G.value==='post')pose(-.73,.5);
 else if(G.value==='surround')pose(-1.15,.77);
 else if(G.value==='glassfit')pose(-.25,.73);
 else if(['driver','padding','shell','trimseat'].includes(G.value))pose(-.98,.36);
 else if(['discfit','caliper','splash'].includes(G.value))pose(-.51,.32);
 else if(G.value==='pivots')pose(-.72,.85);
 else if(G.value==='interior')pose(-.23,.97);
 else if(G.value==='frontaxle')pose(2.25,.45);
 else if(G.value==='suspension')pose(-1.13,.45);
 else if(G.value==='spindle')pose(-.88,.29);
 else if(G.value==='steering')pose(2.06,.48);
 else if(G.value==='rack')pose(1.32,.63);
 else if(G.value==='column')pose(.68,.25);
 else if(G.value==='handwheel')pose(1.19,.56);
 else if(G.value==='universal')pose(.16,.49);
 else if(G.value==='columnfit')pose(1.09,.36);
 else if(G.value==='wheel')pose(-.48,.22);
 else if(G.value==='signal')pose(-.26,.46);
 else if(G.value==='targa')pose(1.09,.58);
 else if(G.value==='roofunder')pose(-1.39,-1.13);
 else if(G.value==='roofline')pose(.83,.34);
 else if(G.value==='trunk')pose(.76,.39);
 else if(G.value==='quarters')pose(.26,.17);
 else if(G.value==='deck')pose(.67,.65);
 else if(G.value==='corner')pose(-.99,.34);
 else if(G.value==='bumper')pose(-1.13,.37);
 else if(['nose','wings'].includes(G.value))pose(-.96,.31);
 else if(['front','rear','inner','outer','seal38','seal40','rearalt'].includes(G.value))pose(-.46,.38);else pose();
 show();
}
let previousGroup=null;
category.onchange=()=>{
 if(previousGroup){G.value=previousGroup;previousGroup=null}
 const available=catalog.filter(matches);
 if(available.length&&!available.some(views[G.value][1])){
  previousGroup=G.value;G.value=viewFor(available[0]);
 }
 change();
};
G.onchange=()=>{previousGroup=null;history.replaceState(null,'','#'+encodeURIComponent(G.value));change()};$('query').oninput=listing;$('filter').onchange=listing;
$('shaftOffset').onchange=$('range').oninput=()=>draw();$('reset').onclick=()=>{category.value='';category.onchange()};
$('restore').onclick=()=>{hidden.clear();show()};
$('face').onclick=()=>pose(-pi/2,.025);$('side').onclick=()=>pose(0,0);$('top').onclick=()=>pose(0,pi/2);$('bottom').onclick=()=>pose(0,-pi/2);
$('turn').onclick=()=>{az+=pi;draw()};
$('hide').onclick=()=>{hidden.add(pick);pick=null;show()};
$('isolate').onclick=()=>{solo=true;pose();show()};$('back').onclick=()=>{solo=false;pose();show()};
function magnify(x){zoom=Math.min(40,Math.max(.15,zoom*x));draw()}
$('in').onclick=()=>magnify(1.3);$('out').onclick=()=>magnify(.77);
canvas.onwheel=e=>{e.preventDefault();magnify(Math.exp(-e.deltaY*.001))};
canvas.oncontextmenu=e=>e.preventDefault();
let drag=null,hoverRequest=0;
const tip=$('hover');
function clearHover(){cancelAnimationFrame(hoverRequest);tip.hidden=true}
function partReference(o){
 if(o.tray)return 'Porsche P/N  '+o.number+' · loose part study';
 if(drainPiece(o))return 'Provisional Porsche P/N  '+o.number;
 if(o.key==='AuxCap')return 'P/N unconfirmed · passenger inlet cap';
 const parent=['P396-56','P099-26','P099-05','P099-47','P149-62','P116-45','P394-60','P395-12','P396-34','P394-05','P387-24','P127-08','P126-19','P123-16','P121-42','P126-38','P115-44','P115-60','P124-23','P123-48','P281-39','P153-53'].includes(o.row)||o.row==='P123-01'||o.group==='Fuel hose clips'||hungPart(o)&&['P167-20','P167-30','P161-29'].includes(o.row)||o.row==='P169-56'||(exhaustParts(o)&&['P167-20','P167-30','P161-29','P152-50'].includes(o.row))||/^(Pump(Can|Port|Head|Plug)|Heat(Box|Vane|Cap|Base|Lever|Wire)|LinkKnuckle)/.test(o.key)||(supportNew(o)&&o.key!=='SupportBar')||/^(Flap(Case|Tab|Vane|Lever)|Sweep(Bridge|Lip|Arm|Head)|PortRear)/.test(o.key)||/^Lift(Well|InnerBush|OuterBush)/.test(o.key)||/^Bay(Pocket|Rail)/.test(o.key)||o.row==='P297-07'||o.group==='Lower hood lock'||o.key.startsWith('AssistSeat')||(hoodPiece(o)&&['P314-03','P314-20'].includes(o.row))||o.group==='Front rain gutter'||(bogePart(o)&&o.row==='P245-12')||/^Pivot(Nut|Ring)/.test(o.key)||(mountStudy(o)&&!o.key.startsWith('JigShim'))||(trailingPart(o)&&o.group!=='Arm mounts')||o.key.startsWith('WESeat')||o.key==='StrutCoil'||(rearMount(o)&&['P185-11','P294-49'].includes(o.row))||o.row==='P102-03'||/^GA(Piston|Ring|Insert|CamGear|CamFast|PumpTie|PumpPin|FilterBase|FilterSeal|SumpRim|SumpScreen|SumpNeck|TempTerminal)/.test(o.key)||(drivePart(o)&&/^(CV(Star|Cage|Ball|Race|Band|Cap|Boot)|HalfShaft|RB|Clutch|Friction|Diaphragm|InputEnd|DiffFastener)/.test(o.key))||(controlsPart(o)&&/^(ClutchTube|ThrottleTube|TubeSupport|ShiftDoubler|PedalEdge|GasFoot|GasPin|InnerLower|OuterLower|SeatTie|WinderKnob)/.test(o.key))||(cabinPart(o)&&!['CrashPad','KneeRoll','MapLidL','MapBinL','MapRimL','DoorPullR','PassengerBinR','GlovePull','GloveFace','GloveBin','RadioBlank','DashAsh','DialPlate','CombiRubber','SpeedRubber','TachRubber'].includes(o.key))||/^(U03|G38|G45|G02|CaliperIn|CaliperOut|Backing|Lining|BoreSeal|FrontPivotBush|RearPivotBush)/.test(o.key)||o.key.startsWith('Cardan')||/^Sill(Rivet|Drive)/.test(o.key)||o.key.startsWith('Letter')||o.group==='Front bearings'||o.group==='Seats';
 return o.number?(parent?'Porsche assembly P/N  ':'Porsche P/N  ')+o.number:'P/N unconfirmed · '+o.row
}
function hover(e){
 if(!ready||drag||e.pointerType==='touch')return;
 const o=draw(e);
 if(!o){clearHover();return}
 $('hoverName').textContent=o.name;
 $('hoverNumber').textContent=partReference(o);
 tip.hidden=false;
 tip.style.left=Math.max(5,Math.min(innerWidth-tip.offsetWidth-7,e.clientX+16))+'px';
 tip.style.top=Math.max(5,e.clientY+tip.offsetHeight+22>innerHeight?e.clientY-tip.offsetHeight-14:e.clientY+18)+'px'
}
canvas.onpointerleave=clearHover;
window.addEventListener('scroll',clearHover,true);window.addEventListener('blur',clearHover);
canvas.onpointerdown=e=>{clearHover();canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,0,e.shiftKey||e.button===2]};
canvas.onpointermove=e=>{
 if(!drag){cancelAnimationFrame(hoverRequest);hoverRequest=requestAnimationFrame(()=>hover(e));return}
 if(!canvas.hasPointerCapture(e.pointerId))return;
 const x=e.clientX-drag[0],y=e.clientY-drag[1];
 if(drag[3]){pan[0]+=2*x/canvas.clientWidth;pan[1]-=2*y/canvas.clientHeight}
 else{az-=.008*x;el=Math.max(-pi/2,Math.min(pi/2,el+.008*y))}
 drag=[e.clientX,e.clientY,drag[2]+Math.hypot(x,y),drag[3]];draw()};
canvas.onpointerup=e=>{
 if(drag&&drag[2]<5&&ready&&!solo){selectPart(draw(e))}drag=null};
canvas.onpointercancel=()=>drag=null;
canvas.ondblclick=()=>{if(solo){solo=false;pose();show()}else if(pick){solo=true;pose();show()}};
window.onresize=()=>draw();
window.onkeydown=e=>{if(e.key==='Escape'){solo=false;pick=null;pose();show()}};
// Independent camera, selection and GPU resources. The two canvases share
// the mesh decoder and renderer, never the mutable pose of an occurrence.
const inspect=(()=>{
 const canvas=$('detailCanvas'),source=$('detailSource'),range=$('detailRange');
 const state={canvas,active:[],prints:new Map(),secondary:true,range,solo:false,pick:null,G:{value:''}};
 let version=0,lastPick=null,lastView='',drag=null,loaded=false;
 const options=document.createElement('optgroup');
 options.label='Assemblies';
 for(const [id,[name,test]] of Object.entries(views)){
  if(catalog.filter(test).length>1)options.append(new Option(name,'view/'+id));
 }
 source.append(options);
 function drawDetail(){
  $('detailAmount').textContent=range.value+'%';
  if(loaded&&state.active.length)renderScene(state,null);
 }
 function reset(){
  Object.assign(state,{az:-.64,el:.42,zoom:1,pan:[0,0]});
  range.value=0;drawDetail();
 }
 function release(items){
  if(!state.gl)return;
  for(const item of items){
   if(item.vao)state.gl.deleteVertexArray(item.vao);
   for(const buffer of item.buffers)state.gl.deleteBuffer(buffer);
  }
 }
 function message(text){
  $('detailMessage').textContent=text;$('detailMessage').hidden=!text;
 }
 async function load(){
  const ticket=++version,mode=source.value,group=mode==='group',single=mode==='part';
  const view=mode.startsWith('view/')?mode.slice(5):G.value;
  const items=single?(pick?[pick]:[]):group?(pick?active.filter(o=>o.group===pick.group):[]):
   mode==='current'?active:catalog.filter(views[view][1]);
  const identity=items.map(o=>o.i).join(',');
  if(loaded&&state.mode===mode&&state.G.value===view&&state.identity===identity)return;
  loaded=false;release(state.active);state.active=[];
  if(state.gl)state.gl.clear(state.gl.COLOR_BUFFER_BIT|state.gl.DEPTH_BUFFER_BIT);
  state.G.value=view;state.identity=identity;state.mode=mode;reset();
  range.disabled=items.length<2&&!items[0]?.bearingFaces;
  $('detailCount').textContent=items.length?items.length+' '+(items.length===1?'part':'parts'):'';
  $('detailTitle').textContent=!items.length?'':single?pick.name:group?pick.group:views[view][0];
  $('detailInfo').textContent=!items.length?'':single?[pick.key,partReference(pick),pick.category,pick.size.join(' × ')+' mm'].join('  /  '):'Drag to orbit · Shift-drag to pan · Scroll to zoom';
  if(!items.length){message('Select a part above or choose an assembly here.');return}
  const copies=items.map(o=>({...o,vao:null,buffers:[]}));
  try{
   if(!state.program){
    state.gl=canvas.getContext('webgl2',{antialias:true,alpha:true,preserveDrawingBuffer:true});
    state.program=makeProgram(state.gl,state.prints);
   }
   for(let i=0;i<copies.length;i+=12){
    message('Preparing detail · '+i+' / '+copies.length);
    await Promise.all(copies.slice(i,i+12).map(o=>unpack(o,state.gl)));
    if(ticket!==version){release(copies);return}
   }
   state.active=copies;loaded=true;message('');drawDetail();
  }catch(e){release(copies);if(ticket===version)message('Detail view unavailable. '+e.message)}
 }
 function follow(){
  if(pick&&pick!==lastPick)source.value='part';
  lastPick=pick;
  if(source.value.startsWith('view/')&&lastView===source.value)return;
  lastView=source.value;load();
 }
 source.onchange=()=>{lastView=source.value;load()};
 function scale(f){state.zoom=Math.max(.15,Math.min(50,state.zoom*f));drawDetail()}
 $('detailReset').onclick=reset;$('detailIn').onclick=()=>scale(1.3);$('detailOut').onclick=()=>scale(1/1.3);
 range.oninput=drawDetail;
 canvas.onwheel=e=>{if(!loaded)return;e.preventDefault();scale(Math.exp(-e.deltaY*.001))};
 canvas.oncontextmenu=e=>e.preventDefault();
 canvas.onpointerdown=e=>{
  if(!loaded)return;
  canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,e.shiftKey||e.button===2]
 };
 canvas.onpointermove=e=>{
  if(!drag||!canvas.hasPointerCapture(e.pointerId))return;
  const dx=e.clientX-drag[0],dy=e.clientY-drag[1];
  if(drag[2]){state.pan[0]+=2*dx/canvas.clientWidth;state.pan[1]-=2*dy/canvas.clientHeight}
  else{state.az-=.008*dx;state.el=Math.max(-pi/2,Math.min(pi/2,state.el+.008*dy))}
  drag=[e.clientX,e.clientY,drag[2]];drawDetail()
 };
 canvas.onpointerup=canvas.onpointercancel=()=>{drag=null};
 canvas.ondblclick=reset;
 window.addEventListener('resize',drawDetail);
 return {follow,state};
})();
function openView(){
 category.value='';previousGroup=null;
 const key=decodeURIComponent(location.hash.slice(1));
 G.value=Object.hasOwn(views,key)?key:'service';change();
}
try{init();openView();window.addEventListener('hashchange',openView)}catch(e){problem(e)}
