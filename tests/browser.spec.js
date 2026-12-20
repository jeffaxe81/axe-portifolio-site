const {test,expect}=require('@playwright/test');
const AxeBuilder=require('@axe-core/playwright').default;
for(const [path,lang] of [['/','pt-BR'],['/en.html','en-US'],['/es.html','es']]){
 test('catalog '+lang,async({page})=>{
 await page.goto('http://127.0.0.1:8000'+path);
 await expect(page.locator('html')).toHaveAttribute('lang',lang);
 await expect(page.locator('.project:visible')).toHaveCount(16);
 await page.locator('#search').fill('Dispatch');
 await expect(page.locator('.project:visible')).toHaveCount(1);
 await page.locator('#search').clear();
 await page.locator('[data-filter="IA"]').click();
 await expect(page.locator('.project:visible')).toHaveCount(2);
 await page.locator('[data-filter="Todos"]').click();
 const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
 expect(result.violations).toEqual([]);
 });
 test('mobile '+lang,async({page})=>{
 await page.setViewportSize({width:390,height:844});
 await page.goto('http://127.0.0.1:8000'+path);
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBeTruthy();
 });
}
