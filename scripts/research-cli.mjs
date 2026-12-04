import { research } from '../src/research.mjs';
let query='';for await(const c of process.stdin)query+=c;
try{console.log(JSON.stringify(await research(query)))}catch(e){console.error(e.message);process.exit(1)}
