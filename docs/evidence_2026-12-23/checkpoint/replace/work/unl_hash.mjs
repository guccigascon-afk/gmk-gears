import {calculateUniversalNetlistHash as h} from './unl/node_modules/@intelligentelectron/universal-netlist/dist/parsers/universal/reader.js';
import fs from 'fs'; for(const f of process.argv.slice(2)){const j=JSON.parse(fs.readFileSync(f));j.metadata.netlistHash=h(j);fs.writeFileSync(f,JSON.stringify(j))}
