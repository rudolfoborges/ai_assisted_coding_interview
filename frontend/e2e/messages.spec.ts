import { expect, test } from "@playwright/test";

// One spec per user journey from the spec in .scratch/<feature>/spec.md. Prefer role/label selectors over CSS.

test.describe("messages journey", () => {
  test("user posts a message and sees it at the top of the list", async ({
    page,
  }) => {
    await page.goto("/");
    await expect(
      page.getByRole("heading", { name: "Messages", level: 1 }),
    ).toBeVisible();

    const text = `E2E message ${Date.now()}`;
    await page.getByRole("textbox", { name: "Message" }).fill(text);
    await page.getByRole("button", { name: "Post message" }).click();

    const list = page.getByRole("list", { name: "Messages" });
    await expect(list.getByRole("listitem").first()).toContainText(text);
    await expect(page.getByRole("textbox", { name: "Message" })).toHaveValue(
      "",
    );
  });

  test("blank messages cannot be posted", async ({ page }) => {
    await page.goto("/");

    await page.getByRole("textbox", { name: "Message" }).fill("   ");

    await expect(
      page.getByRole("button", { name: "Post message" }),
    ).toBeDisabled();
  });
});
