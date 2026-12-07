const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
for(const m of s.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)){const seen={};for(const f of m[1].matchAll(/^(?:async )?function\s+([A-Za-z0-9_$]+)\s*\(/gm))(seen[f[1]]||=[]).push(1);const d=Object.keys(seen).filter(k=>seen[k].length>1);console.log('functions',Object.keys(seen).length,'duplicates',d)}
