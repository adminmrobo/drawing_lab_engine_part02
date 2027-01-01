const fs=require('fs');global.window=global;const R='/home/claude/drawing_lab_engine_part02/';const vm=require('vm');
for(const f of ['poses.js','rig.js'])vm.runInThisContext(fs.readFileSync(R+f,'utf8'),{filename:f});
const C=JSON.parse(process.argv[2]),n=process.argv[3];RIG.use(C);
const out={R:RIG.R};for(const k of process.argv[4].split(',')){const b=fs.readFileSync(`/tmp/p_${k}.bin`),p=new Int16Array(b.buffer,b.byteOffset,b.length/2);const w=RIG.weights(k,p,p.length/3);fs.writeFileSync(`/tmp/wi_${k}.bin`,Buffer.from(w[0]));fs.writeFileSync(`/tmp/ww_${k}.bin`,Buffer.from(w[1]))}
console.log(JSON.stringify(out.R));
