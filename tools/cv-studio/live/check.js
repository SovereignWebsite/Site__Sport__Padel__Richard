let check=(x)=>{if(!x)throw Error('QA')};check(nums.length===23)
for(let b of pins){b.click();check($('hero').src.startsWith('data:image'))}
$('zoom').click();$('gallery').click();$('forward').click();$('closeBtn').click()
$('anatomy').click();for(let b of tabs)b.click()
$('split').value=40;$('split').dispatchEvent(new Event('input'));frame(800,true);check(goal===.4)
$('reset').click();tabs[0].click();spread=.8;frame(0,true);check(draw&&gl.getContext('webgl').getError()===0)
document.title='PASS '+[innerWidth,innerHeight,document.body.scrollWidth,document.body.scrollHeight]
