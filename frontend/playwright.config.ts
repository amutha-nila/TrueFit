import {defineConfig} from "@playwright/test";

export default defineConfig({
  testDir:"./tests",
  use:{baseURL:"http://localhost:3000"},
  webServer:[
    {
      command:"python -m uvicorn app.main:app --host 127.0.0.1 --port 8000",
      cwd:"../backend",
      url:"http://localhost:8000/health",
      reuseExistingServer:false,
      env:{
        DATABASE_URL:"sqlite:///./playwright.db",
        APP_SECRET_KEY:"playwright_app_secret_key_that_is_long_enough",
        CSRF_SECRET_KEY:"playwright_csrf_secret_key_that_is_long_enough",
        COOKIE_SECURE:"false",
        CORS_ORIGINS:"http://localhost:3000",
      },
    },
    {
      command:"npm run dev",
      cwd:".",
      url:"http://localhost:3000",
      reuseExistingServer:false,
    },
  ],
});
