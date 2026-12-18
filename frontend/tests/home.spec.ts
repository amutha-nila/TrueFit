import {test, expect} from "@playwright/test";

test("landing page shows TrueFit value proposition", async ({page}) => {
  await page.goto("/");
  await expect(page.getByRole("heading",{name:/Your size/i})).toBeVisible();
  await expect(page.getByText(/Your fit, your rules/i)).toBeVisible();
});

test("unauthorized and login error states are visible", async ({page}) => {
  await page.goto("/");
  await expect(page.getByRole("heading",{name:"Create your account or sign in"})).toBeVisible();
  await page.getByLabel("Email").fill("missing@example.com");
  await page.getByLabel("Password").fill("correct-horse-battery");
  await page.getByRole("button",{name:"Sign in"}).click();
  await expect(page.getByRole("status")).toContainText("Invalid email or password");
});

test("registration, profile, measurement and recommendation workflow", async ({page}) => {
  const email = `playwright-${Date.now()}@example.com`;
  await page.goto("/");
  await page.getByLabel("Email").fill(email);
  await page.getByLabel("Password").fill("correct-horse-battery");
  await page.getByRole("button",{name:"Create account"}).click();
  await expect(page.getByText("You're signed in. Let's set up your fit profile.")).toBeVisible();
  await expect(page.getByRole("heading",{name:"Your fit workspace"})).toBeVisible();

  await page.getByRole("button",{name:"Create body profile"}).click();
  await expect(page.getByText("Profile created. Add your measurements below.")).toBeVisible();
  await page.getByLabel("Chest measurement (cm)").fill("96");
  await page.getByRole("button",{name:"Save profile details"}).click();
  await expect(page.getByText("Measurements and T-shirt preference saved.")).toBeVisible();

  await page.getByLabel(/Demo catalogue/i).count();
  await page.getByRole("combobox").last().selectOption({index:1});
  await page.getByRole("button",{name:"Get recommendation"}).click();
  await expect(page.getByRole("status")).toContainText(/matched|outside_chart|needs_measurements/);
});

test("login, dashboard access and logout persist through the real API", async ({page}) => {
  const email = `login-${Date.now()}@example.com`;
  await page.goto("/");
  await page.getByLabel("Email").fill(email);
  await page.getByLabel("Password").fill("correct-horse-battery");
  await page.getByRole("button",{name:"Create account"}).click();
  await expect(page.getByRole("heading",{name:"Your fit workspace"})).toBeVisible();
  await page.getByRole("button",{name:"Sign out"}).click();
  await expect(page.getByRole("heading",{name:"Create your account or sign in"})).toBeVisible();

  await page.getByLabel("Email").fill(email);
  await page.getByLabel("Password").fill("correct-horse-battery");
  await page.getByRole("button",{name:"Sign in"}).click();
  await expect(page.getByRole("heading",{name:"Your fit workspace"})).toBeVisible();
});
