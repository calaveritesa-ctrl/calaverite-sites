// Runs the exact build + validate steps of `vitrin build --validate` (vitrin-cli 1.5.0) without its login hook.
import buildService from '/tmp/vcli/node_modules/@zidsa/vitrin-cli/dist/utils/build.js';
import { validateThemeStructureDetailed, findDiscouragedTemplates } from '/tmp/vcli/node_modules/@zidsa/vitrin-cli/dist/utils/themeValidation.js';
const [,, path, out, name] = process.argv;
const v = await validateThemeStructureDetailed(path, 'theme');
console.log('structure valid:', v.valid, 'missing:', JSON.stringify(v.missing));
const disc = await findDiscouragedTemplates(path);
console.log('discouraged templates:', JSON.stringify(disc));
if (!v.valid) process.exit(1);
await buildService.removeDSStore(path);
const zip = await buildService.zipTheme(name, path, { output: out, compression: 9, useTemp: false });
console.log('ZIP', zip);
