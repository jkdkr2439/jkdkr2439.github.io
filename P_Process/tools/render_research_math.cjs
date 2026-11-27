// Import-time only: render math to static HTML+MathML so readers need no CDN.
const fs = require('node:fs');
const katex = require(process.argv[2]);
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const output = input.map(({tex,display}) => katex.renderToString(tex, {
  displayMode:display, throwOnError:true, strict:'ignore', output:'htmlAndMathml', trust:false,
}));
process.stdout.write(JSON.stringify(output));
