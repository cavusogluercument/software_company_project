const { defineConfig, devices } = require('@playwright/test');
module.exports = defineConfig({
 testDir: './tests', retries: process.env.CI ? 2 : 0,
 reporter: [['list'], ['html', {open:'never'}]],
 use: {baseURL:'http://127.0.0.1:8000', trace:'retain-on-failure'},
 webServer: {command:'python -m http.server 8000 --bind 127.0.0.1',url:'http://127.0.0.1:8000',reuseExistingServer:!process.env.CI},
 projects:[{name:'desktop',use:{...devices['Desktop Chrome']}},{name:'mobile',use:{...devices['Pixel 7']}}]
});