from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,os
root=Path(__file__).resolve().parents[1]
assets=root/'assets/screenshots'
assets.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    executable=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
    b=p.chromium.launch(executable_path=executable if Path(executable).exists() else None,headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1440,'height':1080},device_scale_factor=1,accept_downloads=True)
    page.set_default_timeout(5000)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('dialog',lambda d:d.accept())
    def boot(demo=False,saved=None):
        html=(root/'index.html').read_text()
        html=re.sub(r'<link rel="stylesheet" href="([^"]+)"\s*/?>',lambda m:'<style>'+ (root/m[1]).read_text()+'</style>',html)
        scripts=re.findall(r'<script src="([^"]+)" defer></script>',html)
        html=re.sub(r'<script src="[^"]+" defer></script>','',html)
        page.set_content(html)
        page.evaluate("saved=>{const map=new Map();if(saved)map.set('blindspot.workspace.v06',saved);Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>map.get(k)??null,setItem:(k,v)=>map.set(k,v),removeItem:k=>map.delete(k)}})}",saved)
        for name in scripts:
            script=(root/name).read_text()
            if name=='app.js' and demo:script=script.replace('new URLSearchParams(location.search)','new URLSearchParams("?demo=1")')
            page.add_script_tag(content=script)
    def shot(name,full=False):
        page.evaluate('document.fonts.ready')
        page.screenshot(path=str(assets/name),full_page=full,animations='disabled')
    boot()
    assert page.locator('#tourLaunch').is_visible()
    assert page.locator('#tourLaunch').get_attribute('href')=='?demo=1'
    shot('01-dashboard.png')
    page.locator('[data-view=queue]').click()
    page.locator('#assignee').fill('기존 작업 담당자')
    page.locator('#status').select_option('추가자료 요청')
    page.locator('#note').fill('기존 작업 원문 확인')
    page.locator('#save').click()
    saved=page.evaluate("localStorage.getItem('blindspot.workspace.v06')")
    assert '기존 작업 담당자' in saved
    page.close()
    page=b.new_page(viewport={'width':1440,'height':1080},device_scale_factor=1,accept_downloads=True)
    page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
    boot(True,saved)
    assert page.locator('#tourTitle').inner_text().startswith('1.')
    assert page.locator('#tourSteps button').count()==6
    assert page.locator('#tourExit').is_visible()
    shot('02-guided-demo.png')
    page.locator('#tourNext').click()
    assert page.locator('#tourTitle').inner_text().startswith('2.')
    page.locator('#assignee').fill('시설관리팀')
    page.locator('#due').fill('2026-12-08')
    page.locator('#status').select_option('추가자료 요청')
    page.locator('#note').fill('보수 후 재측정 자료 및 전문가 판정 기록 확인 요청')
    page.locator('#save').click()
    assert page.evaluate("localStorage.getItem('blindspot.workspace.v06')")==saved
    shot('03-evidence-review.png',True)
    page.locator('#tourNext').click()
    assert page.locator('#geoMap [data-map-key]').count()==3
    shot('04-facility-map.png',True)
    page.locator('#tourNext').click()
    assert page.locator('#sourceCards .source-card').count()==4
    shot('05-public-data.png',True)
    page.locator('#tourNext').click()
    page.locator('#docSample').click()
    assert page.locator('#docCandidates [data-candidate]').count()==5
    shot('06-document-analysis.png',True)
    page.locator('#tourNext').click()
    assert '시설관리팀' in page.locator('#taskRows').inner_text()
    assert '시연 모드' in page.locator('#storageNotice').inner_text()
    shot('07-workflow-report.png',True)
    with page.expect_download() as d:page.locator('#taskReport').click()
    report=Path(d.value.path()).read_text()
    assert '시설관리팀' in report and '보수 후 재측정 자료' in report
    with page.expect_download() as d:page.locator('#taskBackup').click()
    backup=json.loads(Path(d.value.path()).read_text())
    assert any(r['assignee']=='시설관리팀' for r in backup['review'].values())
    page.locator('#taskClear').click()
    assert page.evaluate("localStorage.getItem('blindspot.workspace.v06')")==saved
    assert '시설관리팀' not in page.locator('#taskRows').inner_text()
    page.locator('#tourNext').click()
    assert page.locator('#tourTitle').inner_text().startswith('1.')
    page.set_viewport_size({'width':390,'height':844})
    for step in range(6):
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (step,page.evaluate('document.documentElement.scrollWidth'))
        page.locator('#tourNext').click()
    assert not errors,errors
    b.close()
    print('Browser checks passed: guided navigation, review, storage isolation, map, source cards, document demo, report, backup, reset, mobile widths.')
