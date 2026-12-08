const puppeteer = require('puppeteer');

(async () => {
    const browser = await puppeteer.launch({ headless: true });
    const page = await browser.newPage();

    page.on('pageerror', err => {
        console.error('PAGE ERROR CAUGHT:', err.message);
        console.error(err.stack);
    });

    page.on('console', msg => {
        if (msg.type() === 'error') {
            console.error('CONSOLE ERROR:', msg.text());
        }
    });

    try {
        await page.goto('http://localhost:8090', { waitUntil: 'domcontentloaded' });
        await new Promise(r => setTimeout(r, 1000));
    } catch(e) {
        console.error('GOTO ERROR:', e.message);
    } finally {
        await browser.close();
    }
})();
