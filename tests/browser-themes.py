"""Local browser regression. Run with a Chromium executable and static server,
e.g. python3 tests/browser-themes.py http://127.0.0.1:4191 /tmp/chromium.
Only synthetic workspace data is used; external tracker/cloud traffic is blocked."""
import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
base=sys.argv[1].rstrip('/') if len(sys.argv)>1 else 'http://127.0.0.1:4191'
exe=sys.argv[2] if len(sys.argv)>2 else '/tmp/chromium'
OUT=Path(sys.argv[3]) if len(sys.argv)>3 else None
themes=['Original Watercolor','Morning Garden','Monsoon Notebook']
pages=['Today','Planner','Focus','Academic','Projects','Roadmap','Wellness','Analytics','Journal','Settings']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe,headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
    c=b.new_context(viewport={'width':1440,'height':1000},service_workers='allow')
    c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg=c.new_page(); errors=[];pg.on('pageerror',lambda e:errors.append(str(e))); broken=[]
    pg.on('response',lambda res:broken.append((res.status,res.url)) if res.status>=400 and res.url.startswith(base) else None)
    pg.goto(base+'/index.html',wait_until='domcontentloaded',timeout=25000)
    pg.wait_for_selector('.dashboard .now-card',timeout=15000)
    assert pg.evaluate("document.body.dataset.theme")==themes[0]
    assert pg.locator(".progress-card").count()==1
    assert pg.evaluate("document.querySelector('.courses-quick').textContent.includes('CSE')"),'real courses'
    assert pg.evaluate("document.querySelector('.devpath-quick').textContent.includes('Phase')"),'real roadmap'
    assert pg.evaluate("document.querySelectorAll('.week-card .date-strip button').length")==7
    # Place a synthetic saved record in the existing real workspace via app data functions.
    pg.evaluate("() => {state.profile.name='Pranto';state.journals[today()]={writing:'QA preserved journal'};state.studyTotals[today()]=77;save({sync:false});render()}")
    assert 'Pranto' in pg.locator('.hero h1').inner_text()
    assert '1h 17m' in pg.locator('.stat-grid').inner_text()
    print('Real dashboard data and existing course/DevPath integration PASS',flush=True)
    # Gallery: exactly three themes, switching all and reloading persists.
    for theme in themes:
        pg.locator("#topbar [data-act=theme-picker]").click()
        assert pg.locator('.theme-option').count()==3
        pg.locator('.theme-option[data-value="'+theme+'"]').click()
        assert pg.evaluate("document.body.dataset.theme")==theme
        assert pg.evaluate("getComputedStyle(document.querySelector('.progress-art')).backgroundImage.includes('art-')")
        assert pg.locator('.habit-meter').count()==4
        assert pg.evaluate("state.journals[today()].writing")== 'QA preserved journal'
        if OUT: pg.screenshot(path=str(OUT/(theme.replace(' ','_')+'_desktop.png')),animations='disabled')
        for width,height in [(320,720),(390,844),(768,1024),(1024,768),(1440,1000),(1920,1080)]:
            pg.set_viewport_size({'width':width,'height':height})
            pg.wait_for_timeout(90)
            overflow=pg.evaluate("document.documentElement.scrollWidth > innerWidth+1")
            assert not overflow,(theme,width,pg.evaluate("document.documentElement.scrollWidth"))
            if width==390:
                assert pg.evaluate("document.querySelector('.progress-art').getBoundingClientRect().width>100")
                assert pg.evaluate("document.querySelector('.progress-card').getBoundingClientRect().top<300")
            if width==390 and OUT: pg.screenshot(path=str(OUT/(theme.replace(' ','_')+'_mobile.png')),animations='disabled')
        pg.set_viewport_size({'width':1440,'height':1000})
    pg.reload(wait_until='domcontentloaded');pg.wait_for_selector('.now-card')
    assert pg.evaluate("document.body.dataset.theme")==themes[-1]
    assert pg.evaluate("state.journals[today()].writing")== 'QA preserved journal'
    print('All 3 themes × 6 viewports, preference persistence, journal preserved PASS',flush=True)
    # Legacy V8 backup validation maps retired appearance only, not arbitrary invalid values.
    assert pg.evaluate("() => {let x=clone(state);x.prefs.theme='Forest Zen';validateBackup(x);return x.prefs.theme==='Monsoon Notebook'&&x.journals[today()].writing==='QA preserved journal'}")
    assert pg.evaluate("() => {let x=clone(state);x.prefs.theme='unknown';try{validateBackup(x);return false}catch{return true}}")
    # Date changes and seven-column planner
    pg.locator('.week-card [data-act=open-week]').click()
    pg.wait_for_selector('.week-planner-grid')
    assert pg.locator('.week-planner-grid [data-day-drop]').count()==7
    pg.set_viewport_size({'width':390,'height':844})
    assert pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    assert pg.locator('#mobile button').count()==5
    pg.locator('#mobile [data-act=more]').click()
    assert pg.locator('#dialog [data-to=Analytics]').count()==1
    pg.locator('#dialog [data-act=dialog-close]').click()
    # All ten original pages remain available.
    pg.set_viewport_size({'width':1440,'height':1000})
    for name in pages:
        pg.locator('#sidebar [data-to="'+name+'"]').last.click()
        pg.wait_for_timeout(90)
        assert pg.locator('#page').inner_text().strip(),name
        assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),name
    print('10 existing pages, weekly columns, mobile navigation, legacy backup compatibility PASS',flush=True)
    # Preserve focus lifecycle and real timer routing. Add a real upcoming study block to synthetic test day.
    pg.evaluate("() => {goto('Today');selected=today();let now=clockAt();let d=materialize();let id='qa-focus-task';d.tasks={};d.tasks[id]={id,title:'QA focus study',start:now.time,end:hhmm((mins(now.time)+30)%1440),cat:'STUDY',position:-100,status:'pending',priority:'Normal',subtasks:{}};save({sync:false});render()}")
    pg.wait_for_selector('.now-card')
    pg.locator('.now-card [data-act=current-focus]').click()
    assert pg.evaluate("timer.activity")=='running'
    assert pg.evaluate("timer.context.task")=='qa-focus-task'
    pg.locator('[data-act=timer-toggle]').click()
    assert pg.evaluate("timer.activity")=='paused'
    print('Current routine one-click linked focus start/pause PASS',flush=True)
    # Keep PWA app-shell cache offline; no network requests to external analytics/cloud.
    pg.locator('#sidebar [data-to=Today]').last.click()
    pg.wait_for_function("navigator.serviceWorker.controller !== null",timeout=20000)
    assert pg.evaluate("async() => (await caches.keys()).some(k=>k.includes('watercolor'))")
    c.set_offline(True);pg.reload(wait_until='domcontentloaded');pg.wait_for_selector('.now-card')
    assert pg.evaluate("state.journals[today()].writing")== 'QA preserved journal'
    assert pg.evaluate("document.body.dataset.theme")==themes[-1]
    print('Service worker installed, offline reload and data preserved PASS',flush=True)
    assert not errors, errors
    assert not broken, broken
    print('No local HTTP errors or application JS exceptions',flush=True)
    b.close()
