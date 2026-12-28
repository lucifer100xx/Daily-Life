"""Capture actual rendered preview with synthetic workspace fixtures, no live data."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=sys.argv[1]; EXE=sys.argv[2]; OUT=Path(sys.argv[3]);OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EXE,headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
    c=b.new_context(viewport={'width':1440,'height':1080},device_scale_factor=1)
    c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(BASE) else r.abort())
    pg=c.new_page();pg.goto(BASE+'/index.html',wait_until='domcontentloaded');pg.wait_for_selector('.progress-card')
    pg.evaluate("""() => {
      state.profile.name='Pranto';let d=materialize(today());
      let rows=ordered(d);rows.slice(0,14).forEach(t=>{t.status='done'});
      d.priorities={qa1:{id:'qa1',title:'Revise Theory of Computing notes',priority:'High',done:true,position:0},qa2:{id:'qa2',title:'Complete one Java practice problem',priority:'High',done:false,position:1},qa3:{id:'qa3',title:'Plan tomorrow in Planner',priority:'Normal',done:false,position:2}};
      state.studyTotals[today()]=147;state.wellness[today()]={water:6,walk:35,exercise:5,sleep:7.5,mood:'Content',energy:4,habits:{breakfast:true,lunch:true,movement:true}};
      items(state.courses).forEach((c,i)=>c.progress=[72,64,48,58,36,81][i%6]);
      const phase=items(state.roadmap)[0];if(phase)items(phase.topics).slice(0,2).forEach(t=>t.done=true);
      save({sync:false});render()
    }""")
    for theme in ['Original Watercolor','Morning Garden','Monsoon Notebook']:
      pg.evaluate("(name) => {state.prefs.theme=name;save({sync:false});render()}",theme)
      pg.wait_for_timeout(350);pg.evaluate("document.fonts.ready")
      pg.screenshot(path=str(OUT/(theme.replace(' ','_')+'_desktop.png')),animations='disabled')
      pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(200)
      pg.screenshot(path=str(OUT/(theme.replace(' ','_')+'_mobile.png')),animations='disabled')
      pg.locator('.focus-panel').scroll_into_view_if_needed();pg.wait_for_timeout(100)
      pg.screenshot(path=str(OUT/(theme.replace(' ','_')+'_mobile_more.png')),animations='disabled')
      pg.evaluate("window.scrollTo(0,0)")
      pg.set_viewport_size({'width':1440,'height':1080})
      print(theme,'actual screenshot captured',flush=True)
    b.close()
