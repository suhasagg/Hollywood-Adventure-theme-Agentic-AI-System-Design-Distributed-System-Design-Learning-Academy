from pathlib import Path
import base64,json
p=Path(__file__).resolve().parent
js=(p/'game.js').read_text(); data={x.name:'data:image/jpeg;base64,'+base64.b64encode(x.read_bytes()).decode() for x in (p/'assets').glob('*.jpg')}
js=js.replace("const white=tex(),faces=",'const ASSETS='+json.dumps(data)+';const white=tex(),faces=').replace("tex('assets/'+n+'-face.jpg',true)","tex(ASSETS[n+'-face.jpg'],true)").replace("tex('assets/'+n+'-art.jpg')","tex(ASSETS[n+'-art.jpg'])").replace('src="assets/${[\'keanu\',\'tom\',\'dwayne\'][i]}-art.jpg"','src="${ASSETS[[\'keanu\',\'tom\',\'dwayne\'][i]+\'-art.jpg\']}"')
(p/'Play.html').write_text((p/'index.html').read_text().replace('<script src="curriculum.js"></script>','<script>'+(p/'curriculum.js').read_text()+'</script>').replace('<script src="game.js"></script>','<script>'+js+'</script>'))
