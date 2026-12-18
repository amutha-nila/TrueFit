import {defineConfig} from "@playwright/test";

export default defineConfig({
  testDir:"./tests",
  testMatch:"compose.spec.ts",
  use:{baseURL:"http://localhost:3000"},
});
