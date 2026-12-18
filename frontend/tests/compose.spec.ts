import {test, expect} from "@playwright/test";

test("Compose landing page and API health are reachable", async ({page, request}) => {
  await page.goto("/");
  await expect(page.getByRole("heading",{name:/Your size/i})).toBeVisible();

  const health = await request.get("http://localhost:8000/health");
  expect(health.status()).toBe(200);
  await expect(page.getByRole("heading",{name:"Create your account or sign in"})).toBeVisible();
});

test("Compose real registration and dashboard workflow", async ({page}) => {
  const email = `compose-${Date.now()}@example.com`;
  await page.goto("/");
  await page.getByLabel("Email").fill(email);
  await page.getByLabel("Password").fill("correct-horse-battery");
  await page.getByRole("button",{name:"Create account"}).click();
  await expect(page.getByRole("heading",{name:"Your fit workspace"})).toBeVisible();
});

test("authentication button exposes a meaningful disabled loading state", async ({page}) => {
  await page.goto("/");
  await page.getByLabel("Email").fill("loading@example.com");
  await page.getByLabel("Password").fill("correct-horse-battery");
  await page.route("http://localhost:8000/auth/login", async route => {
    await new Promise(resolve => setTimeout(resolve, 500));
    await route.fulfill({
      status:401,
      contentType:"application/json",
      body:JSON.stringify({detail:"Invalid email or password"}),
    });
  });
  await page.getByRole("button",{name:"Sign in"}).click();
  await expect(page.getByRole("button",{name:"Sign in"})).toBeDisabled();
  await expect(page.getByRole("status")).toContainText("Invalid email or password");
});
