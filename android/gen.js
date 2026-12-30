const {TwaManifest, TwaGenerator, ConsoleLog} = require('/workspace/myanmar-route-android/node_modules/@bubblewrap/core');
(async () => {
  const m = await TwaManifest.fromFile('./twa-manifest.json');
  const g = new TwaGenerator();
  await g.createTwaProject(process.cwd(), m, new ConsoleLog('gen'), (p, msg) => console.log(p, msg || ''));
  console.log('done');
})().catch(e => { console.error(e); process.exit(1); });
